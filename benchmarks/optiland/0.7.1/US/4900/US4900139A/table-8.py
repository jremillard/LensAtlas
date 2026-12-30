"""Projection television lens with a thin correction lens, 6 lenses, f = 96.87 mm. Optiland 0.7.1.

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

POSITIONS = {  # d10
    1: (45.21,),
    2: (46.12,),
    3: (44.05,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -2.013e-07, -4.457e-10, 3.147e-13, -1.513e-16, 3.487e-20, -2.575e-24),
    2: (0.0, 2.863e-07, -1.806e-10, 1.593e-13, 4.444e-17, -6.001e-20, 1.777e-23),
    9: (0.0, 9.194e-07, 9.549e-10, -2.721e-13, 1.107e-16, -4.843e-20, 5.51e-24),
    10: (0.0, 1.532e-06, 8.778e-10, 3.84e-15, -9.903e-17, 6.608e-20, -1.801e-23),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (79.527, 14.0, 1.491),  # 1
        (380.482, 14.45, None),
        (-116.43, 4.5, 1.62),
        (93.704, 0.1, None),
        (93.126, 31.0, 1.517),  # 5
        (-93.126, 0.2, None),
        (73.005, 20.0, 1.517),
        (-7708.286, 16.87, None),
        (-94.045, 8.0, 1.491),
        (-83.071, d10, None),  # 10
        (-53.241, 5.75, 1.62),
        (-130.0, 8.0, 1.435),
        (INF, -5.49793, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-8")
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
