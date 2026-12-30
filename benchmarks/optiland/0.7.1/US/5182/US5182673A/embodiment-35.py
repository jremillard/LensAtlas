"""Zoom lens, 10 elements, 36.001 to 102.003 mm, f/2.61 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (24.042, 7.175407),
    2: (9.461, 17.53275),
    3: (0.8, 34.96637),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.846484, -1.12322e-05, -4.84492e-08, -2.69408e-10, 2.51257e-13),
    16: (0.265859, 1.88387e-05, 5.64907e-07, -7.33958e-09, 5.52681e-11),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-77.523, 1.2, 1.883),  # 1
        (31.489, 1.047, None),
        (33.625, 4.798, 1.84666),
        (190.541, d4, None),
        (19.146, 7.762, 1.617),  # 5
        (-68285.929, 0.1, None),
        (24.454, 3.766, 1.59181),
        (-185.395, 1.029, None),
        (-57.432, 1.018, 1.8503),
        (23.155, 8.052, 1.51728),  # 10
        (-27.941, 1.021, None),
        (INF, 1.218, None),
        (-51.024, 9.554, 1.63636),
        (-10.613, 1.0, 1.883),
        (-47.608, 7.405, None),  # 15
        (-13.103, 1.2, 1.755),
        (248.312, 4.152, 1.84666),
        (-39.79, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-35")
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
