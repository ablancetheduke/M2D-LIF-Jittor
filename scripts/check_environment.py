"""Print the minimum environment information required for this reproduction."""

import platform


def main() -> None:
    print(f"Python platform: {platform.platform()}")
    try:
        import jittor as jt
    except ImportError as error:
        print("Jittor is not installed yet.")
        print("Install it with: python -m pip install jittor")
        raise SystemExit(1) from error

    print(f"Jittor version: {jt.__version__}")
    print(f"CUDA enabled: {jt.has_cuda}")
    if jt.has_cuda:
        jt.flags.use_cuda = 1
        check = jt.ones((2, 2)) @ jt.ones((2, 2))
        check.sync()
        print(f"CUDA smoke test: {check.numpy().tolist()}")


if __name__ == "__main__":
    main()
