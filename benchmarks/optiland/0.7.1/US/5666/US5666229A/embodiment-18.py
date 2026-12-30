"""Zoom lens, 10 elements, 38.807 to 110.54 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.1349, 4.0186, 3.0139, 15.6978, 9.367093),
    2: (16.3256, 1.507, 5.5256, 1.5071, 52.18304),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (46.1529, 3.767, 1.5186),  # 1
        (-42.3759, 1.507, 1.86074),
        (-74.51, d3, None),
        (-20.8372, 1.256, 1.77279),
        (22.4232, 1.256, None),  # 5
        (21.2435, 1.884, 1.86074),
        (72.018, d7, None),
        (177.2496, 1.758, 1.5186),
        (-24.1704, d9, None),
        (INF, 1.884, None),  # 10
        (36.178, 3.516, 1.5168),
        (-11.4427, 1.256, 1.80518),
        (-21.5337, d13, None),
        (-315.6313, 2.888, 1.80518),
        (-30.6587, 0.782, None),  # 15
        (-86.566, 1.381, 1.84042),
        (120.3806, 4.867, None),
        (-15.5225, 1.507, 1.77279),
        (-185.4644, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-18")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
