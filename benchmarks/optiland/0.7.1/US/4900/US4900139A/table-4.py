"""Projection television lens with a thin correction lens, 6 lenses, f = 67.94 mm. Optiland 0.7.1.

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
    1: (29.55,),
    2: (29.96,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -1.074e-06, -1.105e-09, 8.36e-13, -1.195e-15, 6.78e-19, -2.118e-22),
    9: (0.0, 1.299e-06, 1.361e-09, 1.851e-12, 6.225e-16, -3.643e-18, 1.561e-21),
    10: (0.0, 2.701e-06, 2.393e-09, 1.398e-12, 9.554e-16, -2.834e-18, 1.139e-21),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (64.117, 10.0, 1.491),  # 1
        (454.508, 7.933, None),
        (-88.724, 6.0, 1.62),
        (88.724, 2.29, None),
        (133.595, 15.0, 1.517),  # 5
        (-81.13, 0.1, None),
        (52.655, 20.0, 1.517),
        (-145.278, 11.189, None),
        (-81.119, 6.0, 1.491),
        (-65.972, d10, None),  # 10
        (-35.209, 3.2, 1.62),
        (-125.0, 7.53, 1.41),
        (INF, -2.3007, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4900139A/table-4")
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
print(json.dumps(out))
