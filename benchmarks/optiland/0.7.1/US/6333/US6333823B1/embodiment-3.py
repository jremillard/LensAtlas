"""Zoom lens for a digital camera, 9 elements, 7.5 to 21.2 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.38  # no value depends on it

POSITIONS = {  # d2, d8, d9, d16, d20
    1: (2.0, 21.973, 9.896, 6.232, 0.0022),
    2: (12.665, 11.308, 1.209, 14.919, 0.0051),
    3: (12.66, 11.313, 0.952, 15.176, 0.005),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.0005924, -8.105e-06, -1.539e-07),
}  # fmt: skip


def rows(d2, d8, d9, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.275, 5.388, 1.48749),  # 1
        (414.22, d2, None),
        (29.368, 1.4, 1.834),
        (7.469, 4.364, None),
        (-30.929, 1.3, 1.804),  # 5
        (21.539, 0.663, None),
        (15.481, 3.2, 1.80518),
        (-187.627, d8, None),
        (INF, d9, None),
        (9.08, 2.773, 1.497),  # 10
        (825.601, 0.1, None),
        (10.006, 2.527, 1.48749),
        (229.6, 1.2, 1.84666),
        (18.788, 1.893, None),
        (18.0, 1.3, 1.6691),  # 15
        (10.879, d16, None),
        (-40.629, 2.0, 1.6727),
        (-20.908, 4.999, None),
        (INF, 3.79, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6333823B1/embodiment-3")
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
