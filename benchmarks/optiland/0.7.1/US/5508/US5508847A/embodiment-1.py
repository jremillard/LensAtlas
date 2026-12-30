"""Zoom lens, 13 elements, 76.5 to 292 mm, f/4.61 to 5.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d18, d21
    1: (1.7915, 3.5488, 46.3521, 34.913, 38.3281),
    2: (27.3961, 19.7091, 15.6734, 23.8268, 63.9327),
    3: (62.8201, 19.3674, 3.7959, 0.622, 99.3567),
}


def rows(d5, d8, d11, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (284.843, 1.8, 1.80454),  # 1
        (66.244, 7.3, 1.49782),
        (-506.222, 0.2, None),
        (75.029, 7.0, 1.51823),
        (-327.593, d5, None),  # 5
        (-101.06, 1.6, 1.54814),
        (22.847, 4.3, 1.6727),
        (93.254, d8, None),
        (-45.767, 1.5, 1.79631),
        (52.841, 3.5, 1.64831),  # 10
        (-52.363, d11, None),
        (125.53, 1.8, 1.86074),
        (51.372, 4.5, None),
        (119.505, 2.5, 1.64),
        (-105.952, 0.5, None),  # 15
        (49.85, 4.5, 1.6228),
        (-33.059, 1.3, 1.65128),
        (-100.053, d18, None),
        (186.308, 3.0, 1.80458),
        (-44.327, 1.4, 1.80454),  # 20
        (37.341, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508847A/embodiment-1")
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
