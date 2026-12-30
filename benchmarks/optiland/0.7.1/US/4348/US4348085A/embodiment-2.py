"""Camera lens, 14 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.431, 0.27, 1.50137),  # 1
    (10.292, 0.005, None),
    (2.02, 0.074, 1.78797),
    (0.897, 0.181, None),
    (1.313, 0.074, 1.78797),  # 5
    (0.875, 0.172, None),
    (1.792, 0.074, 1.74629),
    (1.141, 0.196, None),
    (-6.042, 0.064, 1.80218),
    (4.337, 0.191, 1.59507),  # 10
    (-2.637, 0.017, None),
    (17.304, 0.696, 1.7552),
    (-8.824, 0.005, None),
    (2.127, 0.054, 1.6968),
    (1.147, 0.103, None),  # 15
    (1.137, 0.333, 1.6223),
    (-1.985, 0.142, None),
    (-3.824, 0.123, 1.72342),
    (-1.261, 0.083, None),
    (-0.94, 0.431, 1.713),  # 20
    (-0.9, 0.162, 1.79504),
    (2.463, 0.076, None),
    (-8.761, 0.186, 1.76684),
    (-1.191, 0.005, None),
    (3.152, 0.228, 1.50032),  # 25
    (-2.279, 1.853, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348085A/embodiment-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
