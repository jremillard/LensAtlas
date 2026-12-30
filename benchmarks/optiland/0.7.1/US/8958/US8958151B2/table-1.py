"""Eyepiece, 8 elements, 17.5 to 8.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.44  # no value depends on it

POSITIONS = {  # d1, d4, d9, d14
    1: (17.2, 18.89, 18.44, -14.492936),
    2: (14.7, 10.83, 29.7, -17.702047),
    3: (15.1, 0.7, 42.3, -20.159397),
}

ASPHERES = {  # surface: K
    4: (-0.72,),
}  # fmt: skip


def rows(d1, d4, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-114.92, 1.5, 1.8052),
        (60.0, 8.1, 1.6935),
        (-24.468, d4, None),
        (80.0, 2.0, 1.8052),  # 5
        (34.0, 12.2, 1.7292),
        (-64.0, 0.2, None),
        (36.5, 6.5, 1.6516),
        (170.0, d9, None),
        (-64.0, 1.2, 1.5168),  # 10
        (36.5, 3.7, None),
        (-36.5, 4.5, 1.7174),
        (-17.5, 1.5, 1.5168),
        (66.438, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8958151B2/table-1")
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
