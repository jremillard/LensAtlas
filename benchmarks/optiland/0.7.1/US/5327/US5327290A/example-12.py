"""Zoom lens, 3 elements, 39.3 to 68.2 mm, f/3.6 to 6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d6
    1: (24.881, 11.087049),
    2: (18.64, 25.704466),
    3: (13.9, 44.946424),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.17535, -2.9592e-05, 1.2066e-07, -2.0055e-08, 8.2177e-10, -1.1741e-11),
    2: (1.3617, 2.7941e-05, 5.4904e-07, 9.8187e-10, 8.4612e-12, -1.1309e-12),
    4: (0.3359, 4.3666e-05, 4.2178e-08, 7.1801e-10, 1.8344e-11, 1.3664e-13),
    5: (1.6567, 2.4062e-05, -2.1968e-07, 1.3828e-09, -8.8598e-12, 1.3382e-14),
    6: (0.3573, 1.7944e-06, 5.5391e-08, -1.8417e-09, 1.1461e-11, -2.7114e-14),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-45.265, 2.737, 1.84666),  # 1
        (-134.812, 6.647, None),
        (443.093, 4.479, 1.5168),
        (-13.153, d4, None),
        (-32.438, 1.044, 1.729),  # 5
        (115.276, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-12")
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
