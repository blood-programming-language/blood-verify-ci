# blood-verify-ci — Repository trust-file and local link evidence gate

**Repository trust-file and local link evidence gate.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental local v0.2.0 upgrade candidate. Blood-native code targets compiler 0.0.28. GitHub publication and remote CI are separate gates.

## Verify

```sh
python3 -m unittest discover -v
```

Audit a repository: `python3 verify.py /path/to/repository`. A failed gate exits nonzero; external URLs are not checked by this local gate.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Repository trust-file and local link evidence gate. |
| Where is the implementation? | [verify.py](verify.py). |
| Is this production-ready? | No. Local checks, not a security certification or search score. |

## Reference

- [Agent instructions](skills/blood-verify-ci/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.
