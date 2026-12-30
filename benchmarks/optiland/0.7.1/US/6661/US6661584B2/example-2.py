"""Zoom lens, 11 elements, 38.9 to 150.4 mm, f/4.6 to 11.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (1.29, 4.71, 15.13, 7.398017),
    2: (5.91, 5.34, 8.99, 24.982201),
    3: (13.4, 4.91, 2.64, 74.38802),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 1.43847e-05, 5.31788e-08, -1.14246e-10),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-20.851, 0.9, 1.84666),  # 1
        (-28.711, 0.12, None),
        (37.815, 2.4, 1.48749),
        (-33.376, d4, None),
        (-25.829, 1.04, 1.772499),  # 5
        (58.994, 0.81, None),
        (127.773, 2.4, 1.761821),
        (-23.911, 0.5, None),
        (INF, d9, None),
        (-12.669, 0.7, 1.800999),  # 10
        (-21.686, 1.32, None),
        (-41.245, 2.73, 1.48749),
        (-18.638, 0.12, None),
        (56.477, 0.9, 1.846659),
        (23.042, 4.37, 1.583126),  # 15
        (-19.861, d16, None),
        (-41.762, 2.9, 1.84666),
        (-20.565, 0.59, None),
        (-22.536, 1.3, 1.772499),
        (584.277, 3.85, None),  # 20
        (-20.418, 1.5, 1.772499),
        (-144.439, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-2")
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
