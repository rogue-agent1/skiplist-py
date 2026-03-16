#!/usr/bin/env python3
"""Skip list — probabilistic sorted data structure."""
import random, argparse, json, os
class Node:
    def __init__(self, key=None, val=None, level=0):
        self.key=key; self.val=val; self.forward=[None]*(level+1)
class SkipList:
    def __init__(self, max_level=16, p=0.5):
        self.max_level=max_level; self.p=p; self.header=Node(level=max_level); self.level=0
    def _random_level(self):
        l=0
        while random.random()<self.p and l<self.max_level: l+=1
        return l
    def insert(self, key, val):
        update=[None]*(self.max_level+1); curr=self.header
        for i in range(self.level,-1,-1):
            while curr.forward[i] and curr.forward[i].key<key: curr=curr.forward[i]
            update[i]=curr
        curr=curr.forward[0]
        if curr and curr.key==key: curr.val=val; return
        l=self._random_level()
        if l>self.level:
            for i in range(self.level+1,l+1): update[i]=self.header
            self.level=l
        n=Node(key,val,l)
        for i in range(l+1): n.forward[i]=update[i].forward[i]; update[i].forward[i]=n
    def search(self, key):
        curr=self.header
        for i in range(self.level,-1,-1):
            while curr.forward[i] and curr.forward[i].key<key: curr=curr.forward[i]
        curr=curr.forward[0]
        return curr.val if curr and curr.key==key else None
    def items(self):
        r=[]; curr=self.header.forward[0]
        while curr: r.append((curr.key,curr.val)); curr=curr.forward[0]
        return r
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("set"); a.add_argument("key"); a.add_argument("value")
    a=sub.add_parser("get"); a.add_argument("key")
    sub.add_parser("list")
    args=p.parse_args(); sl=SkipList()
    if args.cmd=="set": sl.insert(args.key, args.value); print("OK")
    elif args.cmd=="get": print(sl.search(args.key) or "not found")
    elif args.cmd=="list":
        for k,v in sl.items(): print(f"{k}: {v}")
if __name__ == "__main__": main()
