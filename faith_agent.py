#!/usr/bin/env python3
"""Faith Curriculum Agent - Meko shared memory script.

By Carol Sue Luce

Faith the teacher/tutor and Hope the social worker helper share one
Meko memory book named Faith. What Faith saves, Hope can find.

Your Meko API key stays secret on your own computer:

    export MEKO_API_KEY="your-own-key-here"

Never put your key in GitHub, chat, or this code.

Usage:
    python3 faith_agent.py datapacks
    python3 faith_agent.py remember "Faith teaches and tutors."
    python3 faith_agent.py search "Faith teaches"
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://mcp.mekodata.ai/mcp"
DATAPACK_NAME = "Faith"


class MekoError(RuntimeError):
    pass


class Meko:
    """Small Meko MCP client. No extra packages needed."""

    def __init__(self, api_key):
        self.api_key = api_key
        self.session = None
        self.protocol = "2025-11-25"
        self.sequence = 0

    def send(self, method, params, notification=False):
        self.sequence += 1
        body = {"jsonrpc": "2.0", "method": method, "params": params}
        request_id = None
        if not notification:
            request_id = self.sequence
            body["id"] = request_id
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "MCP-Protocol-Version": self.protocol,
            "Authorization": f"Bearer {self.api_key}",
        }
        if self.session:
            headers["Mcp-Session-Id"] = self.session
        request = urllib.request.Request(
            ENDPOINT, data=json.dumps(body).encode(), headers=headers, method="POST"
        )
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                session = response.headers.get("Mcp-Session-Id")
                if session:
                    self.session = session
                if notification:
                    return None
                return self.read_result(response, request_id)
        except urllib.error.HTTPError as error:
            raise MekoError(f"Meko returned HTTP {error.code}") from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise MekoError("Meko request did not complete") from None

    @staticmethod
    def decode(payload, request_id):
        message = json.loads(payload)
        if not isinstance(message, dict) or message.get("id") != request_id:
            return None
        if "error" in message:
            raise MekoError("Meko returned an error")
        return message.get("result") or {}

    def read_result(self, response, request_id):
        content_type = response.headers.get_content_type()
        if content_type == "application/json":
            result = self.decode(response.read(), request_id)
            if result is None:
                raise MekoError("Meko returned the wrong reply")
            return result
        if content_type != "text/event-stream":
            raise MekoError("Meko returned an unsupported reply")
        data = []
        while True:
            line = response.readline()
            if not line:
                raise MekoError("Meko reply ended early")
            line = line.rstrip(b"\r\n")
            if line.startswith(b"data:"):
                data.append(line[5:].lstrip(b" "))
            elif not line and data:
                result = self.decode(b"\n".join(data), request_id)
                data.clear()
                if result is not None:
                    return result

    def initialize(self):
        result = self.send(
            "initialize",
            {
                "protocolVersion": self.protocol,
                "capabilities": {},
                "clientInfo": {"name": "faith-curriculum-agent", "version": "1"},
            },
        )
        protocol = result.get("protocolVersion")
        if isinstance(protocol, str):
            self.protocol = protocol
        self.send("notifications/initialized", {}, notification=True)

    def call(self, name, arguments):
        return self.send("tools/call", {"name": name, "arguments": arguments})


def text_of(result):
    parts = []
    for item in result.get("content") or []:
        if isinstance(item, dict) and item.get("type") == "text":
            parts.append(item.get("text") or "")
    return "\n".join(parts) or json.dumps(result, indent=2)


def find_faith_datapack(meko):
    """Return the datapack id named Faith, or None."""
    result = meko.call("datapack_list", {})
    raw = text_of(result)
    try:
        data = json.loads(raw)
    except ValueError:
        return None, raw
    packs = data if isinstance(data, list) else data.get("datapacks") or []
    for pack in packs:
        if isinstance(pack, dict) and pack.get("name") == DATAPACK_NAME:
            return pack.get("id") or pack.get("datapack_id"), raw
    return None, raw


def main():
    parser = argparse.ArgumentParser(description="Faith Curriculum Agent (Meko memory)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("datapacks", help="List your Meko datapacks")
    remember = sub.add_parser("remember", help="Faith saves a memory in Meko")
    remember.add_argument("text")
    search = sub.add_parser("search", help="Hope searches the shared memory")
    search.add_argument("text")
    args = parser.parse_args()

    api_key = os.environ.get("MEKO_API_KEY")
    if not api_key:
        print("Set MEKO_API_KEY on your own computer first. Keep it secret.")
        return 1

    meko = Meko(api_key)
    meko.initialize()

    if args.command == "datapacks":
        print(text_of(meko.call("datapack_list", {})))
        return 0

    datapack_id, raw = find_faith_datapack(meko)
    arguments = {"content": args.text} if args.command == "remember" else {"query": args.text}
    if datapack_id:
        arguments["datapack_id"] = datapack_id

    if args.command == "remember":
        print("Faith is saving this in the shared Meko memory book...")
        print(text_of(meko.call("memory_add", arguments)))
    else:
        print("Hope is searching the shared Meko memory book...")
        print(text_of(meko.call("memory_search", arguments)))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except MekoError as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1)
