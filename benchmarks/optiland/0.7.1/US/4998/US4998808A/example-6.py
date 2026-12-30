"""Zoom lens, 9 elements, 35.997 to 78.02 mm, f/3.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (10.6069, 9.218015),
    2: (4.6532, 27.421605),
    3: (1.3279, 49.453496),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (16.064, 3.3, 1.54814),  # 1
        (34.852, 2.2, None),
        (-27.264, 1.7, 1.79668),
        (14.35, 0.7, None),
        (19.364, 5.5, 1.51823),  # 5
        (-36.513, 0.2, None),
        (28.962, 4.6, 1.53172),
        (-10.025, 1.7, 1.80458),
        (-14.931, 2.6026, None),
        (131.141, 1.3, 1.50137),  # 10
        (-131.141, d11, None),
        (-35.421, 2.8, 1.80458),
        (-15.791, 1.8, None),
        (-14.773, 1.0, 1.80458),
        (-38.073, 2.6, None),  # 15
        (-14.368, 1.2, 1.6968),
        (-73.062, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998808A/example-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
