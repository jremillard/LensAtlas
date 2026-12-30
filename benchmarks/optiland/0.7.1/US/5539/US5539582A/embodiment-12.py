"""Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d5, d12, d16
    1: (11.64, 6.0, 12.089, 13.39149),
    2: (5.64, 6.0, 5.428, 36.57899),
    3: (2.3, 0.6, 3.1, 65.16972),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.6669e-05, -1.9501e-07, -5.6894e-09, 5.9627e-11, -8.0346e-13),
    7: (0.0, 1.0333e-05, -2.9132e-07, -3.4902e-09, 1.5752e-11, -3.4427e-13),
    13: (0.0, 4.6345e-05, -1.769e-07, 1.5198e-08, -2.0822e-10, 1.1789e-12),
}  # fmt: skip


def rows(d4, d5, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (116.694, 1.1, 1.7545),  # 1
        (15.654, 1.85, None),
        (17.077, 4.3, 1.65446),
        (45.548, d4, None),
        (INF, d5, None),  # 5
        (14.466, 4.55, 1.60311),
        (-1999.999, 0.9, None),
        (-153.34, 4.1, 1.84666),
        (15.537, 0.5, None),
        (22.287, 3.633, 1.6398),  # 10
        (-21.71, 1.7, None),
        (INF, d12, None),
        (-68.951, 3.75, 1.5834),
        (-17.745, 2.45, None),
        (-11.434, 1.0, 1.7545),  # 15
        (-109.908, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539582A/embodiment-12")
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
