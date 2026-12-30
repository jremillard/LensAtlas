"""Zoom lens, 7 elements, 5.91 to 17.08 mm, f/2.87 to 5.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.306, 5.217, 2.683, 1.707729),
    2: (6.004, 11.756, 2.683, 1.705323),
    3: (2.45, 18.275, 2.683, 1.70187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.649217, -3.99494e-05, 3.72675e-07, -6.3937e-08, -1.65169e-10),
    6: (-3.118592, -0.000221615, -3.03817e-05, 1.36226e-06, -1.23324e-07),
    12: (-30.793494, -0.000643456, 2.28798e-05, -3.68614e-07, -2.60155e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (198.34, 1.3, 1.806),  # 1
        (5.233, 1.65, None),
        (9.189, 2.03, 1.847),
        (30.911, d4, None),
        (INF, 0.65, None),  # 5
        (8.253, 2.72, 1.515),
        (-14.206, 0.1, None),
        (11.541, 1.97, 1.804),
        (-5.292, 0.6, 1.648),
        (4.439, d10, None),  # 10
        (38.797, 1.73, 1.515),
        (-16.618, d12, None),
        (INF, 2.35, 1.517),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710934B2/embodiment-5")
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
