"""Projection television lens, 100 mm F/1.05, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 950.9828  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.6893e-07, -1.0637e-10, 1.4122e-15, 4.9309e-19, -1.3292e-21),
    7: (0.0, 2.4629e-06, -7.1711e-09, 1.0783e-11, -7.0781e-15, 1.8469e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (82.3, 26.15, 1.491),  # 1
    (-331.99, 21.95, None),
    (1030.59, 6.54, 1.592),
    (75.64, 8.5, None),
    (87.51, 22.23, 1.62),  # 5
    (-100.0, 49.12, None),
    (-42.09, 4.67, 1.491),
    (INF, 0.01, None),
    (INF, 22.76, 1.536),
    (INF, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4758074A/embodiment-2")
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
