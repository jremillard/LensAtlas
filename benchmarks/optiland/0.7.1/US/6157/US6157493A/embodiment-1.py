"""Zoom lens, 11 elements, 1 to 9.8 mm, f/2.8 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d21
    1: (0.2563, 3.7075, 1.0208, 1.2088, 0.3802223),
    2: (2.699, 1.2648, 0.3689, 1.8608, 0.3800725),
    3: (3.5153, 0.4485, 1.0809, 1.1488, 0.3799778),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.01686, 0.0005332),
    16: (0.0, 0.02614, 7.163e-05),
}  # fmt: skip


def rows(d5, d10, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (12.3103, 0.2733, 1.84666),  # 1
        (4.7275, 1.0221, 1.6968),
        (-65.9617, 0.0641, None),
        (4.4615, 0.6542, 1.8042),
        (12.8156, d5, None),  # 5
        (5.6104, 0.1922, 1.835),
        (1.3056, 0.5485, None),
        (-1.8182, 0.1922, 1.8061),
        (1.3423, 0.4565, 1.84666),
        (-9.8497, d10, None),  # 10
        (INF, 0.3204, None),
        (2.2842, 0.6893, 1.58913),
        (-4.8055, 0.2883, 1.84666),
        (37.3006, d14, None),
        (6.4195, 0.498, 1.58913),  # 15
        (-2.6213, d16, None),
        (INF, 0.1922, 1.62004),
        (0.9611, 0.7208, 1.62041),
        (INF, 0.3, None),
        (INF, 0.6223, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157493A/embodiment-1")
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
