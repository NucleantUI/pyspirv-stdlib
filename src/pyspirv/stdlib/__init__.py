"""PySpirv's standard library: PySpirv modules for shader code.

    from pyspirv.stdlib.fragment.noise import simplex_noise
    from pyspirv.stdlib.fragment import shapes      # shapes.circle(...)
    import pyspirv.stdlib.vertex.transform as transform

Two levels: `fragment` (per-pixel helpers: shaping, color, shapes, matrices,
patterns, random, noise, cellular noise) and `vertex` (transforms, quads,
coordinate spaces, deformations). Only what a shader uses is compiled into it.

See CREDITS.md for where each technique comes from.
"""
