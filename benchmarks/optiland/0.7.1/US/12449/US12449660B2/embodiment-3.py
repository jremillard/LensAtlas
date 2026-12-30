"""Headset eyepiece, 4 elements, 30.44 to 28.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (13.662, 0.5),
    2: (3.469, 10.694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -3.0459e-05, 2.133e-07, -1.4594e-09, 6.7669e-12, -1.8937e-14, 2.8369e-17, -1.7346e-20),
    3: (-4.6146, -4.1028e-05, 5.2651e-07, -2.4409e-09, 5.204e-12, -4.1224e-15, 0.0, 0.0),
    4: (0.0, -3.5348e-05, 1.8735e-07, -8.7176e-10, 2.5943e-12, -4.737e-15, 4.8445e-18, -2.0634e-21),
    9: (-14.168, -1.1243e-05, 1.5013e-08, -1.3717e-11, 3.2206e-15, 0.0, 0.0, 0.0),
    10: (-18.292, -6.1588e-07, 6.9116e-10, -3.4429e-12, 1.0949e-14, -2.0675e-17, 1.9312e-20, -7.0858e-24),
    11: (-14.168, -1.1243e-05, 1.5013e-08, -1.3717e-11, 3.2206e-15, 0.0, 0.0, 0.0),
    17: (-14.168, -1.1243e-05, 1.5013e-08, -1.3717e-11, 3.2206e-15, 0.0, 0.0, 0.0),
    18: (-18.292, -6.1588e-07, 6.9116e-10, -3.4429e-12, 1.0949e-14, -2.0675e-17, 1.9312e-20, -7.0858e-24),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 12.0, None),  # 1
        (96.503, 5.0, 1.545),
        (-45.015, 3.493, 1.657),
        (-110.5, d4, None),
        (INF, 0.1, 1.533),  # 5
        (INF, 0.1, 1.533),
        (INF, 0.1, 1.533),
        (INF, 8.779, 1.545),
        (-95.417, 2.1, 1.657),
        (-108.941, -2.1, "mirror"),  # 10
        (-95.417, -8.779, 1.545),
        (INF, -0.1, 1.533),
        (INF, -0.1, 1.533),
        (INF, 0.1, "mirror"),
        (INF, 0.1, 1.533),  # 15
        (INF, 8.779, 1.545),
        (-95.417, 2.1, 1.657),
        (-108.941, d18, None),
        (INF, 0.1, 1.533),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12449660B2/embodiment-3")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
