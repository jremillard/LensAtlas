"""Zoom lens, 10 elements, 4.326 to 20.414 mm, f/3.52 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21
    1: (1.0, 7.185, 6.642, 6.368, 0.798553),
    2: (6.38, 2.913, 3.31, 9.713, 0.793846),
    3: (14.667, 1.74, 1.0, 12.021, 0.7783999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000161833, -5.01151e-06, 1.5634e-07, -2.73133e-09),
    13: (0.0, -0.000384894, -3.10686e-06, 4.18913e-08, -7.3519e-09),
    19: (0.0, 0.000874485, 3.31797e-05, -1.34631e-06, 1.72647e-07),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (50.06, 1.0, 1.84666),  # 1
        (20.655, 2.88, 1.62299),
        (157.656, 0.1, None),
        (19.698, 2.16, 1.835),
        (49.597, d5, None),  # 5
        (27.058, 0.85, 1.835),
        (4.143, 2.03, None),
        (-16.044, 0.8, 1.8042),
        (9.968, 0.43, None),
        (9.067, 1.8, 1.80518),  # 10
        (-32.711, d11, None),
        (INF, d12, None),
        (6.138, 2.72, 1.58913),
        (-18.91, 0.26, None),
        (14.41, 2.34, 1.48749),  # 15
        (-6.864, 0.8, 1.8061),
        (6.438, 0.22, None),
        (7.959, 1.86, 1.58913),
        (-14.397, d19, None),
        (INF, 1.5, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095564B2/embodiment-1")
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
