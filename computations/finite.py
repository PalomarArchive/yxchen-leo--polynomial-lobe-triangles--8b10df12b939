"""Recheck the finite bounds with the standard Python library."""
import runpy


if __name__ == "__main__":
    for module in ("audit_cover", "family_exact", "integer_opt"):
        print(f"=== {module} ===", flush=True)
        runpy.run_module(module, run_name="__main__")
