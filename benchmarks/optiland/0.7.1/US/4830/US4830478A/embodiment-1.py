"""Projection television lens, 100 mm F/1.05, embodiment 1. Optiland 0.7.1.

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
DISTANCE = 2096.17  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.6899e-08, 9.066e-11, -1.1696e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 6.1854e-07, 1.0128e-10, 4.4314e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.5539e-07, 3.3711e-09, -2.4615e-12, 8.2466e-16, 9.0309e-20, 3.0165e-23, 4.3219e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (88.76, 15.69, 1.491),  # 1
    (223.44, 13.55, None),
    (107.52, 11.01, 1.62),
    (626.9, 11.7, None),
    (219.23, 3.44, 1.805),  # 5
    (68.65, 12.52, None),
    (86.17, 21.33, 1.62),
    (-96.55, 48.09, None),
    (-40.16, 3.44, 1.491),
    (INF, 4.01, None),  # 10
    (INF, 10.32, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-1")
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
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
