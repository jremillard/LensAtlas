"""Zoom lens, 6 elements, 28.94 to 77.3 mm, f/4.8 to 11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.46, 7.99, 8.284934),
    2: (4.73, 4.13, 22.249956),
    3: (9.42, 1.5, 42.516896),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.4149, -0.00030509, -4.383e-06, -9.8385e-08, 3.0131e-10),
    10: (0.0, -2.7032e-05, -4.1339e-07, 7.1629e-09, 1.9807e-11),
    11: (0.0, -0.00011634, -2.3273e-07, -2.107e-09, 5.3586e-11),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-19.117, 1.0, 1.72825),  # 1
        (-54.756, 0.15, None),
        (26.52, 2.86, 1.51823),
        (-26.512, d4, None),
        (INF, 3.0, None),  # 5
        (-13.536, 3.3, 1.52542),
        (-12.241, 0.42, None),
        (-21.466, 4.231, 1.56883),
        (-9.718, d9, None),
        (-336.211, 2.35, 1.52542),  # 10
        (-162.0, 3.26, None),
        (-12.253, 1.5, 1.7859),
        (472.033, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940657B2/embodiment-2")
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
