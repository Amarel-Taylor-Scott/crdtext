# Attribution and Prior Art

`crdtext` is a clean-room, stdlib-only Python implementation of the Replicated Growable Array (RGA) sequence CRDT and supporting distributed-systems primitives:

1. **Replicated Growable Array (RGA)**: Hyun-Gul Roh, Myeongjae Jeon, Jin-Soo Kim, and Joonwon Lee, *"Replicated Abstract Data Types: Building Blocks for Collaborative Applications"*, Journal of Parallel and Distributed Computing, Vol. 71, No. 3 (2011), pp. 354-368.
2. **Conflict-Free Replicated Data Types (CRDTs)**: Marc Shapiro, Nuno Preguica, Carlos Baquero, and Marek Zawirski, *"Conflict-Free Replicated Data Types"*, 13th International Symposium on Stabilization, Safety, and Security of Distributed Systems (SSS 2011), LNCS Vol. 6976, pp. 386-400.
3. **Lamport Logical Clocks & Version Vectors**: Leslie Lamport, *"Time, Clocks, and the Ordering of Events in a Distributed System"*, Communications of the ACM, Vol. 21, No. 7 (1978), pp. 558-565; D. Stott Parker et al., *"Detection of Mutual Inconsistency in Distributed Systems"*, IEEE Transactions on Software Engineering, Vol. SE-9, No. 3 (1983), pp. 240-247.
4. **Non-Interleaving in Collaborative Text Editing**: Martin Kleppmann, Victor B. F. Gomes, Dominic P. Mulligan, and Alastair R. Beresford, *"Interleaving Anomalies in Collaborative Text Editors"*, 6th Workshop on Principles and Practice of Consistency for Distributed Data (PaPoC 2019).

## Related Open-Core & Hosted Ecosystem

- [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) (MIT): Multi-Silo Org Brain generator with continuous `0-100%` analog confidence calibration (`70%` Default Usable Confidence), bidirectional Markdown/Obsidian sync, and MCP server.
- [0-100 Analog Confidence & Contention Grader](https://teleionlabs.com/grader) and [Hosted Plans](https://teleionlabs.com/pricing): Continuous `0-100%` confidence/contention evaluation and hosted remote MCP Org Brain.

No external library code is vendored in this repository. All source code is MIT-licensed.
