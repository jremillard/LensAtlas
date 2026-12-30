"""Camera lens, 8 elements, 6.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.33  # no value depends on it

ROWS = [  # radius, thickness, index
    (17.983, 1.0, 1.72342),  # 1
    (9.184, 2.31, None),
    (54.874, 2.28, 1.7552),
    (-27.827, 0.21, None),
    (26.38, 1.0, 1.7725),  # 5
    (5.539, 1.98, None),
    (-104.707, 1.39, 1.72825),
    (54.943, 3.53, None),
    (21.878, 3.5, 1.80518),
    (-37.751, 7.24, None),  # 10
    (-34.158, 1.0, 1.80518),
    (9.041, 2.08, 1.51742),
    (-10.761, 0.2, None),
    (19.207, 1.55, 1.6968),
    (-17.116, 4.35, None),  # 15
    (INF, 9.0, 1.51633),
    (INF, 3.0, None),
    (INF, 3.29, 1.51633),
    (INF, 0.002967, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924947B2/embodiment-1")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))
