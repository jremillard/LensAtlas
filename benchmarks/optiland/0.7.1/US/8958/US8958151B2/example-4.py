"""Eyepiece, 9 elements, 17.5 to 8.74 mm. Optiland 0.7.1.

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

POSITIONS = {  # d1, d4, d11, d16
    1: (18.5, 18.39, 15.58, -13.523267),
    2: (15.2, 10.69, 26.56, -16.806018),
    3: (15.0, 0.83, 38.9, -19.28785),
}

ASPHERES = {  # surface: K
    4: (-0.58,),
}  # fmt: skip


def rows(d1, d4, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-123.327, 1.5, 1.80518),
        (60.0, 8.2, 1.6935),
        (-25.0, d4, None),
        (119.051, 4.5, 1.72916),  # 5
        (-150.0, 0.2, None),
        (90.0, 1.8, 1.80518),
        (31.5, 10.8, 1.72916),
        (-180.0, 0.2, None),
        (40.0, 5.5, 1.6968),  # 10
        (180.0, d11, None),
        (-93.795, 1.3, 1.5168),
        (35.308, 4.0, None),
        (-32.884, 4.0, 1.7552),
        (-18.5, 1.5, 1.5168),  # 15
        (60.0, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8958151B2/example-4")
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
