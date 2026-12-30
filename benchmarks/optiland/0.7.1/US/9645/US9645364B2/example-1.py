"""Wide-angle lens, 10 elements, 1 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (8.9056, 0.6893, 1.90366),  # 1
    (3.4423, 1.3317, None),
    (9.3427, 0.2919, 1.85026),
    (2.3768, 1.6216, None),
    (-6.2363, 0.2957, 1.618),  # 5
    (4.0503, 0.8208, None),
    (13.8774, 1.4308, 1.80518),
    (-8.4386, 0.0358, None),
    (6.9843, 1.0685, 1.8061),
    (-6.9843, 0.6997, None),  # 10
    (-6.2712, 0.3884, 1.6968),
    (257.549, 0.9061, None),
    (INF, 0.0358, None),
    (9.909, 1.1139, 1.437),
    (-1.1923, 0.5365, 1.84666),  # 15
    (-1.8865, 0.0715, None),
    (3.9985, 1.0109, 1.84666),
    (1.6858, 1.0731, 1.618),
    (-26.1123, 0.1788, None),
    (INF, 0.5365, 1.5168),  # 20
    (INF, 1.613, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9645364B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[18:-1])
print(json.dumps(out))
