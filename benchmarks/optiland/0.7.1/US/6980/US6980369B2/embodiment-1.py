"""Zoom lens, 5 elements, 2.47 to 4.76 mm, f/2.9 to 4.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.12  # no value depends on it

POSITIONS = {  # d5, d9, d12, d14
    1: (5.122, 1.0, 1.834, 1.058243),
    2: (2.693, 4.243, 1.02, 1.064962),
    3: (1.323, 5.924, 0.709, 1.058345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3181748, 0.0004459738, -2.997761e-05, 1.056667e-05, -6.845855e-07),
    11: (3.1598439, 0.0001051034, 2.038691e-05, 1.32926e-06, 1.077672e-07),
    12: (-106.0, 0.0002045692, 0.0002943509, 7.675596e-07, 9.345067e-08),
}  # fmt: skip


def rows(d5, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (9.786, 1.25, 1.50914),  # 1
        (3.126, 1.85, None),
        (14.452, 5.22, 1.50914),
        (9.88, 0.2, None),
        (INF, d5, None),  # 5
        (INF, 0.0, None),
        (6.12, 1.6, 1.63854),
        (-8.645, 0.0, None),
        (INF, d9, None),
        (INF, 0.0, None),  # 10
        (7.664, 1.2, 1.50914),
        (-13.434, d12, None),
        (INF, 1.2, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980369B2/embodiment-1")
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
