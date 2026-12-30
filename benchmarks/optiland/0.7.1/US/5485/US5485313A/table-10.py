"""Zoom lens for an instant camera, 84-217 mm, F/10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (56.512, 2.98, 150.01),
    2: (30.802, 5.516, 150.011),
    3: (8.902, 10.179, 150.016),
    4: (0.166, 13.774, 150.022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (-2.0, -1.3501e-05, -3.6849e-08, 1.4171e-10, -1.1897e-13, -5.54e-15, 1.3771e-17),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (51.6505, 2.0, 1.69401),  # 1
        (24.963, 8.45088, None),
        (-273.0997, 2.0, 1.59142),
        (48.1838, 0.01338, None),
        (36.2373, 4.33358, 1.633),  # 5
        (77.9128, d6, None),
        (49.9913, 1.5, 1.49354),
        (-1491.0411, 0.0, None),
        (27.8996, 9.0, 1.48914),
        (-19.9804, 1.0, 1.765),  # 10
        (-26.929, d11, None),
        (-301.1807, 1.20072, 1.657),
        (20.2215, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5485313A/table-10")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
