"""Zoom lens, 9 elements, 29.028 to 82.132 mm, f/3.68 to 10.41. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (10.31, 8.51),
    2: (2.5, 60.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5460015507, -1.580208730104e-06, -4.780586170732e-07, 1.425807030408e-08, -1.622302301838e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (29.426, 2.3, 1.56732),  # 1
        (110.012, 0.8, None),
        (-35.891, 2.43, 1.8042),
        (12.004, 0.5, None),
        (18.13, 2.88, 1.64769),  # 5
        (-1494.739, 0.38, None),
        (25.296, 5.5, 1.497),
        (-7.232, 4.5, 1.834),
        (-13.676, 0.36, None),
        (237.843, 1.92, 1.5168),  # 10
        (-17.445, 1.0, None),
        (INF, d12, None),
        (-49.256, 2.47, 1.72),
        (-15.453, 1.58, None),
        (-14.911, 1.4, 1.7725),  # 15
        (-99.496, 3.23, None),
        (-12.009, 1.3, 1.713),
        (-48.744, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5596453A/table-2")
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
print(json.dumps(out))
