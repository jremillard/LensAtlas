"""Reproduction lens, 4 elements, 184.5 mm, f/9. Optiland 0.7.1.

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

POSITIONS = {  # d5, d9
    1: (12.505, 142.7439),
    2: (6.545, 175.7078),
    3: (12.505, 142.7439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.2489e-06, 1.5782e-08, -3.0967e-11, -3.2367e-15),
    2: (0.0, 3.6399e-06, 9.1574e-09, 6.1421e-12, -5.6769e-14),
    6: (0.0, -4.7504e-07, -1.2528e-09, 1.1014e-11, -5.4139e-14),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-39.78, 5.1, 1.8467),  # 1
        (-68.84, 8.1, None),
        (123.49, 10.3, 1.671),
        (-53.99, 4.9, None),
        (INF, d5, None),  # 5
        (-169.51, 7.2, 1.744),
        (-43.39, 4.6, None),
        (-39.84, 3.5, 1.7856),
        (263.81, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633758A/embodiment-2")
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
