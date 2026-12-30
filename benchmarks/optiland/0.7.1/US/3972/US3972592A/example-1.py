"""Zoom projection lens, 15 to 30 mm F/1.5, five plastic lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d2, d4, d11
    1: (1.911, 24.114, 8.49),
    2: (25.018, 1.007, 9.38),
}

ASPHERES = {  # surface: K
    3: (-2.41830036,),
    5: (-9.8941031,),
}  # fmt: skip


def rows(d2, d4, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (54.086, 4.0, 1.49168),  # 1
        (-324.17, d2, None),
        (-28.5309960741, 1.6, 1.49168),
        (38.425, d4, None),
        (31.8695033074, 3.631, 1.49168),  # 5
        (-28.253, 0.1, None),
        (9.725, 5.0, 1.49168),
        (-21.155, 4.0, 1.59028),
        (7.2951, 1.932, None),
        (15.403, 6.0, 1.6053),  # 10
        (-33.791, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3972592A/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
print(json.dumps(out))
