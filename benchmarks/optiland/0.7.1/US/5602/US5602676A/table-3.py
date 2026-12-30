"""Zoom lens, 4 elements, 24.71 to 46.55 mm, f/5.8 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (7.997, 6.61),
    2: (4.621, 16.29),
    3: (2.155, 29.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00030406, 9.9716e-06, -1.3814e-07, 7.2086e-10),
    2: (0.0, -8.1179e-05, 1.064e-05, 1.6342e-08, -2.5482e-09),
    6: (-14.541, -0.00021957, 9.8185e-06, -3.9459e-08, 0.0),
    7: (-1.461, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-20.2962, 1.85, 1.844),  # 1
        (-36.27644, 3.133, None),
        (32.7899, 2.647, 1.558),
        (-10.6844, 1.25, None),
        (INF, d5, None),  # 5
        (-15.0423, 1.76, 1.492),
        (-11.30791, 3.342, None),
        (-7.1325, 1.6, 1.72),
        (-23.6368, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5602676A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
print(json.dumps(out))
