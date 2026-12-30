"""Projection lens, 6 elements, 22.921 mm, f/3.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 847.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.8151e-06, -9.3664e-10, 4.4765e-14),
    2: (0.0, -2.7993e-06, -9.4303e-10, 9.0258e-13),
    5: (0.0, -3.9629e-06, -4.6134e-08, 2.3064e-10),
    6: (0.0, 7.5819e-06, -1.077e-08, 1.594e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (96.6983, 7.0, 1.49108),  # 1
    (98.0, 3.0, None),
    (414.28, 2.0, 1.5168),
    (23.74, 65.0, None),
    (-32.9281, 5.0, 1.49108),  # 5
    (-30.0, 6.0, None),
    (509.69, 17.0, 1.61272),
    (-33.0, 10.0, None),
    (64.847, 1.5, 1.84666),
    (24.2, 14.5, 1.61272),  # 10
    (380.0, 41.3018, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5822129A/embodiment-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["img"] = focus(lens)
print(json.dumps(out))
