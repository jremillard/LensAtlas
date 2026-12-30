"""Zoom lens, 9 elements, 36 to 78.799 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (11.0915, 8.823414),
    2: (5.1475, 27.024452),
    3: (1.7475, 49.815132),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (21.896, 3.3, 1.77279),  # 1
        (38.542, 2.2, None),
        (-23.833, 1.5, 1.79631),
        (10.814, 5.0, 1.62374),
        (-82.253, 0.6, None),  # 5
        (36.707, 4.0, 1.66755),
        (-10.006, 2.0, 1.79504),
        (-19.117, 2.201, None),
        (-286.558, 1.2, 1.67025),
        (-46.221, d10, None),  # 10
        (-41.753, 3.0, 1.79504),
        (-16.267, 0.8, None),
        (-20.906, 1.2, 1.834),
        (-79.583, 3.5, None),
        (-12.24, 1.3, 1.834),  # 15
        (-34.254, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-6")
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
