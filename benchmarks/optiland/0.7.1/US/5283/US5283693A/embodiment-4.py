"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (25.194, 44.244606),
    2: (12.185, 53.613271),
    3: (3.33, 65.659608),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.4772, -1.9835e-05, -6.6077e-09, -9.1491e-10),
    5: (0.2911, -1.9849e-05, 5.9001e-08, -1.4707e-09),
    7: (0.0, 9.8005e-06, -3.7611e-07, -1.9401e-09),
    8: (0.0, 6.642e-05, -3.5319e-08, -1.1571e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-4926.347, 1.54, 1.6779),  # 1
        (16.984, 4.143, None),
        (22.506, 3.955, 1.765),
        (45.596, d4, None),
        (14.789, 5.598, 1.51728),  # 5
        (-248.29, 6.038, None),
        (-173.893, 2.52, 1.8335),
        (132.522, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-4")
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
