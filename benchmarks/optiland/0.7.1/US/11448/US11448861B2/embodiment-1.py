"""Zoom lens, 7 elements, 29.94 to 15.18 mm, f/4.39 to 3.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.77  # no value depends on it

POSITIONS = {  # d4, d8, d12
    1: (0.03, 2.14, 6.33),
    2: (3.1, 2.81, 2.59),
    3: (7.48, 0.48, 0.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00055482, -6.7063e-05, 1.9924e-06, -2.8679e-08, 2.1129e-10),
    8: (0.0, 0.0014492, -5.2293e-05, 3.6304e-06, -1.0936e-07, 1.7587e-09),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (8.5227, 3.2648, 1.91),  # 1
        (8.5572, 0.8066, None),
        (-18.141, 0.42, 1.65),
        (14.4384, d4, None),
        (6.9142, 1.0224, 1.74),  # 5
        (-29.1766, 0.03, None),
        (22.9486, 0.55, 1.67),
        (7.0216, d8, None),
        (27.0482, 0.6036, 1.5),
        (-57.3354, 0.0, None),  # 10
        (-57.3354, 1.3721, 1.93),
        (-41.9373, d12, None),
        (-6.1084, 1.2323, 1.93),
        (-6.6345, 14.5, None),
        (INF, 0.21, 1.52),  # 15
        (INF, 0.29, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11448861B2/embodiment-1")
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
