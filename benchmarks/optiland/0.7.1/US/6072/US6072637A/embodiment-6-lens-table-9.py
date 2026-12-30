"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d14, d18
    1: (2.742, 19.6, 22.237, 8.685824),
    2: (18.742, 16.546, 10.475, 38.503663),
    3: (37.742, 12.185, 2.5, 72.835845),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.0387e-06, 1.4003e-08, -1.9371e-10, 1.0911e-12, -2.2935e-15),
    5: (0.0, 2.2111e-05, 7.1361e-08, -1.9282e-10, 1.2651e-13, -2.7882e-15),
    8: (0.0, 3.4892e-05, 9.0608e-08, 2.1963e-09, -1.1066e-11, 2.8057e-15),
    13: (0.0, 1.1678e-05, 4.7826e-07, -1.6743e-08, 2.3096e-10, -2.5236e-14),
    15: (0.0, 1.5706e-06, -8.7296e-08, 4.5867e-09, -2.5741e-11, -8.1964e-16),
    16: (0.0, -1.9052e-05, -1.4488e-07, 2.4153e-09, 7.56e-12, -1.2536e-13),
}  # fmt: skip


def rows(d4, d8, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (31.928, 1.8, 1.84666),  # 1
        (24.683, 0.5, None),
        (27.548, 5.0, 1.5168),
        (356.491, d4, None),
        (-55.734, 1.4, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.6, 1.78472),
        (109.536, d8, None),
        (INF, 0.5, None),
        (23.049, 1.735, 1.84666),  # 10
        (14.235, 0.3, None),
        (14.42, 4.7, 1.51728),
        (-21.587, 0.2, None),
        (INF, d14, None),
        (-56.164, 4.3, 1.84666),  # 15
        (-24.443, 3.3, None),
        (-14.078, 1.302, 1.744),
        (227.83, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6072637A/embodiment-6-lens-table-9")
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
