"""Zoom lens, 8 elements, 28.8 to 77.6 mm, f/3.59 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (39.2667, 0.0, 43.5461),
    2: (13.2412, 6.0, 54.5125),
    3: (0.6663, 12.0, 70.601),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (27.7661, 4.945e-06, -2.0258e-09, 2.4886e-11, -1.7838e-14),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (67.509, 1.7, 1.88067),  # 1
        (28.702, 6.0, None),
        (245.24, 0.03, 1.49521),
        (110.0, 1.7, 1.88067),
        (24.601, 3.49, None),  # 5
        (30.959, 6.5, 1.79504),
        (311.579, d7, None),
        (INF, 0.0, None),
        (24.499, 3.75, 1.48749),
        (-371.259, 0.1, None),  # 10
        (20.26, 3.0, 1.62014),
        (73.132, 4.5, None),
        (-88.888, 3.4, 1.79504),
        (16.449, 1.2, None),
        (42.655, 3.5, 1.66446),  # 15
        (-39.623, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5563739A/embodiment-5")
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
