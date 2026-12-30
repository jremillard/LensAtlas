"""Eyepiece, 7 elements, 17.5 to 8.75 mm. Optiland 0.7.1.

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

POSITIONS = {  # d1, d4, d9, d12
    1: (18.0, 20.0, 20.15, -11.442623),
    2: (15.6, 11.14, 32.74, -14.725638),
    3: (16.4, 0.74, 44.87, -16.904853),
}

ASPHERES = {  # surface: K
    4: (-0.78,),
}  # fmt: skip


def rows(d1, d4, d9, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-131.88, 1.5, 1.8052),
        (56.5, 8.2, 1.6935),
        (-24.468, d4, None),
        (68.77, 1.5, 1.8052),  # 5
        (34.5, 11.5, 1.7292),
        (-70.0, 0.2, None),
        (48.5, 6.0, 1.6204),
        (1000.0, d9, None),
        (-36.1, 5.5, 1.8052),  # 10
        (-15.0, 1.5, 1.7),
        (32.0, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8958151B2/example-3")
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
