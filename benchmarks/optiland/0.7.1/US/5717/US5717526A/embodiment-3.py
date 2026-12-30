"""Zoom lens, 12 elements, 38.6216 to 121.2576 mm, f/4.4 to 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d10, d12, d16, d22
    1: (2.125, 1.9563, 5.0874, 2.5813, 15.9874, 9.3749),
    2: (11.6744, 3.1258, 2.7483, 3.7508, 10.0306, 27.2374),
    3: (18.8249, 3.875, 1.25, 4.5, 6.1617, 45.8662),
}


def rows(d3, d7, d10, d12, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (52.2715, 4.25, 1.5186),  # 1
        (-42.2647, 1.25, 1.86074),
        (-76.2109, d3, None),
        (-41.297, 1.125, 1.835),
        (18.3384, 0.875, None),  # 5
        (17.3788, 2.875, 1.7552),
        (-45.8149, d7, None),
        (-21.3641, 1.125, 1.835),
        (96.8785, 2.0, 1.80518),
        (248.3984, d10, None),  # 10
        (93.3423, 2.125, 1.5168),
        (-22.7568, d12, None),
        (INF, 2.25, None),
        (25.8792, 3.75, 1.5186),
        (-13.2218, 1.125, 1.80458),  # 15
        (-27.2308, d16, None),
        (-121.0199, 3.375, 1.86074),
        (-22.6986, 0.792, None),
        (-34.918, 1.25, 1.835),
        (202.4224, 4.734, None),  # 20
        (-12.6629, 1.375, 1.835),
        (-43.6478, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5717526A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_5"] = focal_length(build(table[13:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
