"""Zoom lens, 10 elements, 5.891 to 58.882 mm, f/2.8 to 3.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18
    1: (0.8, 24.42, 4.66, 2.8, 5.5),
    2: (13.32, 11.82, 2.02, 3.43, 7.59),
    3: (23.4, 2.2, 0.8, 9.01, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (2.4, -0.000238254, -1.67265e-06, -1.31762e-07),
    17: (0.0, -0.000390906, -1.79722e-05, 2.3982e-07),
    18: (8.917, -0.000269983, -2.00008e-05, 4.52634e-07),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (46.655, 1.42, 1.84666),  # 1
        (28.687, 6.19, 1.48749),
        (-966.11, 0.1, None),
        (26.324, 3.69, 1.6968),
        (84.556, d5, None),  # 5
        (72.929, 0.95, 1.834),
        (8.106, 4.47, None),
        (-46.407, 0.85, 1.48749),
        (9.278, 3.1, 1.84666),
        (24.745, d10, None),  # 10
        (INF, d11, None),
        (11.739, 2.0, 1.6935),
        (-103.859, 0.1, None),
        (6.828, 3.67, 1.53172),
        (-360.72, 0.85, 1.84666),  # 15
        (5.018, d16, None),
        (15.189, 2.5, 1.6935),
        (-21.08, d18, None),
        (INF, 3.5, 1.51633),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6587281B2/embodiment-2")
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
