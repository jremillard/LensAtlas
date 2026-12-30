"""Miniature camera lens, 2 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.30726, -0.12599, 1.8009, -14.144, 59.403, -131.58, 121.21),
    2: (2.2171, 0.041705, 0.54018, -1.5075, 8.2928, -6.5863, 0.0),
    3: (12.77, -0.18944, -0.51639, 1.0845, -2.4199, 0.0, 0.0),
    4: (15.449, -0.030803, -0.086594, -0.032235, 0.22793, -0.26552, 0.12771),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9371, 0.824, 1.587),  # 1
    (1.5, 0.452, None),
    (-3.3205, 1.085, 1.587),
    (-3.8901, 0.313, None),
    (INF, 0.7, 1.517),  # 5
    (INF, 0.222, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8023204B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
