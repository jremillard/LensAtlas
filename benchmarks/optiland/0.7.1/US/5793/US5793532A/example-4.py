"""Zoom lens, 6 elements, 20.3 to 58.8 mm, f/4.65 to 8.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9, d13
    1: (12.1285, 0.22, 10.032, 4.992573),
    2: (4.5364, 1.835, 8.7973, 15.290918),
    3: (3.6148, 2.4723, 2.0, 45.76862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00018345, -8.3193e-07, -9.7622e-09, 3.8491e-10),
    8: (0.0, 4.3642e-05, 1.3774e-06, -2.1866e-08, 6.1321e-10),
}  # fmt: skip


def rows(d2, d6, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (50.7769, 1.32, 1.6968),  # 1
        (12.1301, d2, None),
        (12.1199, 4.3, 1.60342),
        (322.7801, 3.171, None),
        (-28.573, 1.25, 1.80518),  # 5
        (32.9013, d6, None),
        (20.4613, 3.5, 1.51823),
        (-10.4804, 0.8, None),
        (INF, d9, None),
        (-17.887, 2.5, 1.60562),  # 10
        (-14.3983, 5.509, None),
        (-11.1043, 1.8, 1.6968),
        (-46.4332, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-4")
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
