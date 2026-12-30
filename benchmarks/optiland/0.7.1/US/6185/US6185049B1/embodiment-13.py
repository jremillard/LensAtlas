"""Zoom lens, 4 elements, 23.2 to 87.75 mm, f/5.65 to 10.75. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9
    1: (2.908, 6.887, 8.995196),
    2: (11.629, 1.495, 36.900846),
    3: (12.542, 0.584, 51.790045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.0015548153, -5.0950737e-05, -3.5299526e-06, 7.2126983e-07, -7.2830247e-08),
    7: (0.0, 0.00036831005, -1.7662464e-05, 1.4355904e-06, -3.1505926e-08, -6.2916163e-10),
    8: (3.2628, -0.00086245886, -1.5505773e-06, 6.503311e-07, -1.1179784e-08, 5.1342515e-11),
    9: (0.0, -0.0011176524, 1.7180212e-05, -1.0642119e-07, -2.0781654e-10, 3.2998343e-12),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-29.533, 0.8, 1.80518),  # 1
        (-57.285, 0.1, None),
        (11.922, 1.4, 1.48749),
        (195.545, d4, None),
        (INF, 1.522, None),  # 5
        (-9.847, 4.5, 1.5251),
        (-5.141, d7, None),
        (-21.163, 0.9, 1.7725),
        (18.37, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185049B1/embodiment-13")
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
