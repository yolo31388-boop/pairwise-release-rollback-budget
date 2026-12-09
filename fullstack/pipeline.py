"""Version-safe batch pipeline.

The workload is stateless and deterministic: every output depends only on the
input payload, so a rollback (process -> reset -> process) reproduces exactly
the same results regardless of how many times it is invoked.  No mutable
module-level state is kept between calls, which keeps concurrent/retried
rollbacks from observing partially-updated state.

Workload contract (see ``bench/probe.py``):
    input  : {"values": [int, ...]}
    output : {"label": sum(values) % 11}
"""

_LABELS = 11


def prepare(items):
    """Warm-up hook.  The implementation is stateless, so this is a no-op."""
    return None


def process(batch, options=None):
    """Map every payload to its label without mutating the inputs."""
    if not batch:
        return []
    labels = _LABELS
    return [{"label": sum(payload["values"]) % labels} for payload in batch]


def reset():
    """Drop any derived state.  Nothing is cached, so this is a no-op."""
    return None
