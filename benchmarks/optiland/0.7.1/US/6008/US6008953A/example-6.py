"""Zoom lens, 6 elements, 29.72 to 84.4 mm, f/4.6 to 10.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (12.98, 7.354208),
    2: (4.49, 38.186693),
    3: (2.09, 62.934384),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.00018184, 1.86655e-06, -1.22958e-08, 1.03601e-09),
    10: (4.39926, -8.67175e-06, 4.07873e-07, -1.23457e-08, 1.1979e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-36.644, 1.88, 1.72782),  # 1
        (626.012, 0.54, None),
        (-168.909, 4.81, 1.48749),
        (-12.198, 1.5, 1.882997),
        (-16.591, 0.95, None),  # 5
        (-80.783, 3.09, 1.48749),
        (-11.28, 0.75, None),
        (INF, d8, None),
        (-53.451, 2.99, 1.72782),
        (-22.639, 3.74, None),  # 10
        (-10.531, 2.13, 1.804),
        (-90.846, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008953A/example-6")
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
