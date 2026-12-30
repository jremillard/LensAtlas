"""Zoom lens, 12 elements, 29.47 to 80.02 mm, f/3.8 to 8.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d22
    1: (12.01, 8.72, 6.106112),
    2: (11.0, 2.56, 27.693919),
    3: (0.8, 2.48, 41.789026),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.6839, -0.0001773, 2.03e-07, -4.483e-08),
    16: (-2.383, -0.0001044, 1.158e-07, -1.694e-09),
}  # fmt: skip


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (104.99, 2.85, 1.51633),  # 1
        (-79.2, 0.84, None),
        (-58.17, 1.2, 1.88299),
        (18.99, 1.07, None),
        (19.98, 3.35, 1.80518),  # 5
        (81.43, d6, None),
        (14.33, 0.9, 1.84665),
        (15.71, 4.8, 1.48749),
        (-16.46, 0.9, 1.84665),
        (-25.87, 2.36, None),  # 10
        (INF, 2.7, None),
        (-26.7, 2.42, 1.80518),
        (65.44, 1.0, None),
        (-59.75, 1.0, 1.65159),
        (27.74, 5.8, 1.804),  # 15
        (-14.65, d16, None),
        (-25.0, 2.49, 1.84665),
        (-17.35, 0.4, None),
        (-23.62, 1.3, 1.69679),
        (-62.18, 4.0, None),  # 20
        (-16.0, 1.99, 1.77249),
        (-170.6, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028716A/lens-table-5")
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
