"""Lens with several focus positions, 10 elements, 85.72 to 85.17 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d16, d18, d20
    1: (10.21, 3.57, 39.004016),
    2: (1.93, 5.99, 44.858007),
}


def rows(d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.997, 4.74, 1.72),  # 1
        (126.624, 0.07, None),
        (40.877, 3.14, 1.58913),
        (48.432, 3.0, None),
        (116.935, 2.63, 1.69895),  # 5
        (38.936, 8.03, None),
        (33.504, 2.63, 1.48749),
        (75.692, 0.1, None),
        (30.387, 3.08, 1.58913),
        (131.641, 2.62, None),  # 10
        (-96.739, 1.2, 1.58267),
        (26.104, 6.72, None),
        (181.133, 1.2, 1.80518),
        (42.719, 0.43, None),
        (42.095, 6.43, 1.834),  # 15
        (-55.486, d16, None),
        (-37.977, 3.19, 1.8061),
        (-26.029, d18, None),
        (-23.511, 1.19, 1.60717),
        (-75.295, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-14")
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
