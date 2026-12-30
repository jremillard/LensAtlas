"""Zoom lens, 11 elements, 30.901 to 68.003 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (8.8777, 10.064358),
    2: (3.9392, 31.171677),
    3: (2.2035, 47.523898),
}


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (45.942, 1.5, 1.79668),  # 1
        (12.121, 2.8, None),
        (17.657, 4.8, 1.65128),
        (-101.245, 2.5, None),
        (-21.118, 4.2, 1.79631),  # 5
        (-26.655, 1.3, None),
        (58.248, 1.0, 1.79631),
        (9.148, 5.2, 1.58267),
        (-74.531, 1.2, None),
        (52.213, 4.6, 1.48749),  # 10
        (-10.095, 2.0, 1.80518),
        (-13.358, 2.38, None),
        (-64.953, 1.2, 1.5186),
        (-36.663, d14, None),
        (-39.202, 2.46, 1.79631),  # 15
        (-15.799, 1.76, None),
        (-15.013, 1.1, 1.713),
        (-81.968, 3.23, None),
        (-12.345, 2.08, 1.713),
        (-60.583, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5126884A/embodiment-4")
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
