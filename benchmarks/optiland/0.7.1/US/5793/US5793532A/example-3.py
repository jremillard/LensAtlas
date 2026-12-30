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
    1: (7.2734, 0.1315, 11.1341, 4.983391),
    2: (2.3396, 0.7412, 8.3372, 15.95244),
    3: (2.8406, 0.7596, 2.0, 45.2014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.3874e-05, 5.1712e-09, -9.7423e-11, -8.4192e-12),
    8: (0.0, 0.00017826, 4.9387e-07, 2.4971e-08, -2.77e-10),
    12: (0.0, 9.3846e-05, 4.2423e-07, 1.2864e-08, -5.2865e-11),
}  # fmt: skip


def rows(d2, d6, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-531.8413, 1.32, 1.6968),  # 1
        (17.7872, d2, None),
        (17.7413, 4.3, 1.58144),
        (-58.8445, 5.281, None),
        (-8.9689, 1.25, 1.84666),  # 5
        (-14.9118, d6, None),
        (30.2262, 4.136, 1.48749),
        (-9.6781, 0.8, None),
        (INF, d9, None),
        (-49.2998, 3.5, 1.58144),  # 10
        (-13.9118, 2.556, None),
        (-9.415, 1.8, 1.741),
        (-1000.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-3")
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
