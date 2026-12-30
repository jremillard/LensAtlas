"""Projection lens for a television tube, 88.86 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 778.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1641588, 1.4528285e-07, -3.1447001e-10, 5.4649631e-14, 5.8785782e-19),
    2: (4.3103714, 8.7222134e-08, -2.4314661e-10, 3.7769396e-14, 3.1237086e-18),
    5: (-27.918533, -1.574237e-07, 3.5476133e-10, 2.5419564e-13, -1.1244196e-16),
    6: (12.823207, 8.5459834e-07, 2.9324099e-10, 5.6273503e-13, -1.5608238e-16),
    7: (0.39626831, -7.2942424e-07, 1.0023198e-09, -3.4842929e-13, 9.8013676e-17),
    10: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (92.857, 9.0, 1.49345),  # 1
    (134.27, 39.0, None),
    (76.78, 21.0, 1.59149),
    (-309.25, 21.5, None),
    (413.78, 8.0, 1.49345),  # 5
    (-165.41, 32.546, None),
    (-50.924, 3.4048, 1.49345),
    (-50.774, 12.0, 1.44473),
    (INF, 13.4, 1.53994),
    (-341.28, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200814A/table-2a")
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
out["image"] = focus(lens)
print(json.dumps(out))
