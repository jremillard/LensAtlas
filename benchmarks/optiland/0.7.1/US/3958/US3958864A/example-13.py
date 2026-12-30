"""Camera lens, 9 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.26535, 0.05552, 1.61765),  # 1
    (0.76789, 0.379649, None),
    (-2.33423, 0.408954, 1.66446),
    (-1.59449, 0.011632, None),
    (0.86457, 0.07434, 1.744),  # 5
    (0.64179, 0.310552, None),
    (1.06323, 0.312497, 1.744),
    (-0.69612, 0.178818, 1.6393),
    (2.6979, 0.170137, None),
    (6.25996, 0.150346, 1.72),  # 10
    (-1.33957, 0.086596, None),
    (-0.84073, 0.193366, 1.80518),
    (1.86314, 0.073888, None),
    (-4.21844, 0.107048, 1.713),
    (-1.01593, 0.00184, None),  # 15
    (44.35558, 0.128783, 1.78831),
    (-1.30095, 1.2709, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-13")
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
