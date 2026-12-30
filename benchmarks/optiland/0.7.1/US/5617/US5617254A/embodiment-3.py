"""Zoom lens, 6 elements, 36.046 to 67.896 mm, f/4.5 to 8.5. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (10.749, 11.63733),
    2: (5.688, 25.99801),
    3: (2.0, 45.7093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (46.84957, -7.82543e-05, 3.07436e-07, -4.52666e-08, 9.44724e-10),
    10: (3.37913, 5.79062e-05, -2.00496e-07, 1.23959e-08, -8.9969e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (12.728, 1.81, 1.58144),  # 1
        (20.087, 1.27, None),
        (-14.856, 1.43, 1.84666),
        (-39.595, 1.36, None),
        (-38.664, 1.98, 1.64769),  # 5
        (-25.25, 0.1, None),
        (81.561, 2.18, 1.58913),
        (-15.917, 0.5, None),
        (INF, d9, None),
        (-38.512, 2.38, 1.62004),  # 10
        (-18.695, 3.48, None),
        (-10.927, 1.5, 1.7725),
        (-60.413, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5617254A/embodiment-3")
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
