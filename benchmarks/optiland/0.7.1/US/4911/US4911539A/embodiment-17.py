"""Zoom lens, 10 elements, 35.784 to 78.221 mm, f/3.5 to 7.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (8.6687, 9.31009),
    2: (3.6287, 27.30747),
    3: (0.8387, 49.08519),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (16.527, 2.95, 1.5168),  # 1
        (283.195, 1.3, None),
        (-50.0, 1.5, 1.84042),
        (28.531, 1.6, None),
        (-13.141, 2.0, 1.62588),  # 5
        (-21.216, 0.2, None),
        (350.054, 3.0, 1.7495),
        (-37.132, 0.2, None),
        (35.426, 4.0, 1.54814),
        (-9.725, 1.0, 1.86074),  # 10
        (-16.307, 1.71, None),
        (INF, 1.0, 1.86074),
        (-86.074, d13, None),
        (-22.991, 2.44, 1.78472),
        (-15.257, 3.37, None),  # 15
        (-12.788, 1.08, 1.834),
        (-42.069, 1.9, None),
        (-17.0, 1.18, 1.834),
        (-30.154, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-17")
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
