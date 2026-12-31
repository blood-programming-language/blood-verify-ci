# blood-verify-ci — Repository evidence and recorded behavioral parity gate

**Repository evidence and recorded behavioral parity gate.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental community project; Blood compiler 0.0.28. This v0.2.1 change is a review candidate until merged and CI passes.

## Verify

```sh
python3 -m unittest discover -v
```

Audit a repository: `python3 verify.py /path/to/repository`. A failed gate exits nonzero; external URLs are not checked by this local gate.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Repository evidence and recorded behavioral parity gate. |
| Where is the implementation? | [verify.py](verify.py). |
| Is this production-ready? | No. Recorded tool-permission audit only, not static effect analysis or a cryptographic signature. |

## Reference

- [Agent instructions](skills/blood-verify-ci/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.

## Related projects

- [Blood Programming Language community](https://github.com/blood-programming-language)
- [Documentation](https://blood-programming-language.github.io/libraries-blood-verify-ci.html)
- [blood-mcp](https://github.com/blood-programming-language/blood-mcp)
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox)

## Blood toolchain

Manifest: [package.blood](package.blood). Check with Blood 0.0.28: `blood check && blood test && blood lint`. The pinned shared CI also checks the build.
[example.blood](example.blood) is a small Blood-domain example, not a native rewrite of the host-language tool.

## Trace parity gate

`python3 trace_gate.py baseline.json candidate.json --allow read` validates schema v2 hash chains, successful completion and allowed recorded tools, then performs exact parity. No tools are re-executed. A mismatch returns a nonzero exit status.
