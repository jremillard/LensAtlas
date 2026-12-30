"""Eyepiece, 3 elements, 63.48 mm, f/18.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1
    1: (10.0,),
    2: (20.0,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.89729e-06, -8.84019e-10, -1.25103e-12, 1.57785e-15),
    3: (0.0, 8.01465e-06, -1.13123e-08, 6.33741e-12, 0.0),
    7: (0.0, -1.82721e-06, 2.989e-09, -7.03142e-13, 0.0),
}  # fmt: skip


def rows(d1):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (INF, 11.72, 1.48749),
        (-39.013, 0.5, None),
        (-104.408, 3.2, 1.634),
        (-550.468, 0.5, None),  # 5
        (-550.0, 5.0, 1.5311),
        (-55.766, 60.66, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11487050B2/table-2")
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
