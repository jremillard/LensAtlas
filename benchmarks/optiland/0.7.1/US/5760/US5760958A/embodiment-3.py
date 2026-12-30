"""Zoom lens, 7 elements, 38.999 to 87.38 mm, f/3.82 to 8.55. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (13.1796, 7.224857),
    2: (7.5746, 21.615694),
    3: (2.5116, 50.73726),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (17.147, 2.2, 1.51454),  # 1
        (46.703, 2.0, None),
        (-18.818, 2.3, 1.77279),
        (16.517, 7.0, 1.5186),
        (-16.409, 0.3, None),  # 5
        (30.082, 3.7, 1.49782),
        (-35.224, 1.2, None),
        (INF, d8, None),
        (-101.873, 3.8, 1.7495),
        (-20.49, 1.3, None),  # 10
        (-22.677, 1.1, 1.86994),
        (4993.416, 6.0, None),
        (-13.767, 1.3, 1.59319),
        (-46.307, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760958A/embodiment-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
