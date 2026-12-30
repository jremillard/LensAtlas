"""Zoom lens, 5 elements, 3.3 to 9.9 mm, f/2.45 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (11.021, 1.5, 3.597319),
    2: (4.534, 4.311, 3.597927),
    3: (0.8, 9.165, 3.599254),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0025951, -7.8587e-05, 0.0, 0.0),
    3: (0.0, -0.0042521, 4.6752e-05, -1.6262e-05, 4.3631e-06),
    4: (0.0, -0.0041396, -1.7057e-05, 0.0, 0.0),
    6: (0.0, -0.00084234, -4.2095e-05, 4.0922e-06, -5.9188e-07),
    8: (0.0, 0.0027789, 0.00022597, -1.9228e-05, 5.5914e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-21.98, 1.5, 1.4914),  # 1
        (2.835, 2.37, None),
        (-44.985, 1.0, 1.84666),
        (-17.979, d4, None),
        (INF, 0.2, None),  # 5
        (3.743, 5.0, 1.4914),
        (-5.223, 0.5, 1.80518),
        (-44.784, 0.5, None),
        (94.249, 1.0, 1.4914),
        (-9.622, d10, None),  # 10
        (INF, 2.85, 1.54426),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025961A/embodiment-19")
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
