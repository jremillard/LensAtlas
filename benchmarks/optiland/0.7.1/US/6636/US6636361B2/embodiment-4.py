"""Zoom projection lens, 12 elements, 34.8 to 44.9 mm, f/2.05 to 2.36. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d15, d20, d22, d30
    1: (14.21, 8.75, 8.2, 0.5, 10.5, 0.7973577),
    2: (1.04, 9.51, 10.41, 10.7, 10.5, 0.8008113),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-3.263, -9.545e-07, 5.148e-11, -1.92e-12),
}  # fmt: skip


def rows(d6, d11, d15, d20, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (92.123, 1.6, 1.582),  # 1
        (23.735, 6.86, None),
        (-78.978, 1.5, 1.487),
        (54.486, 0.27, None),
        (39.218, 4.03, 1.806),  # 5
        (570.446, d6, None),
        (69.8324, 3.21, 1.785),
        (-202.415, 0.15, None),
        (53.569, 5.08, 1.827),
        (-42.304, 1.35, 1.847),  # 10
        (908.451, d11, None),
        (320.798, 2.24, 1.834),
        (-62.162, 0.15, None),
        (353.026, 0.95, 1.587),
        (21.684, d15, None),  # 15
        (-16.6, 1.54, 1.728),
        (62.664, 9.28, 1.487),
        (-24.65, 0.15, None),
        (-243.406, 4.56, 1.658),
        (-38.017, d20, None),  # 20
        (83.906, 5.69, 1.744),
        (-85.397, d22, None),
        (INF, 27.0, 1.516),
        (INF, 0.0, None),
        (INF, 0.2, 1.5),  # 25
        (INF, 0.0, None),
        (INF, 1.1, 1.52),
        (INF, 0.0, None),
        (INF, 1.2, 1.46),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6636361B2/embodiment-4")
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
print(json.dumps(out))
