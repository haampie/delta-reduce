"""delta-reduce: delta-reduction CLI tool for minimising files."""
from .core import reduce_file, run_to_fixpoint

__all__ = ["reduce_file", "run_to_fixpoint"]
