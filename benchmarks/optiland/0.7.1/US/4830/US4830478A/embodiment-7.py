"""Projection television lens, 100 mm F/1.1, embodiment 7. Optiland 0.7.1.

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
DISTANCE = 2090.114  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -9.9058e-07, 9.5723e-11, -9.0488e-15, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 5.4595e-07, -1.6031e-10, -6.8415e-15, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.8342e-07, 3.0986e-09, -2.1881e-12, 8.4873e-16, 8.6246e-20, 2.8056e-23, 3.9689e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2525.57, 19.31, 1.491),  # 1
    (-186.4, 12.77, None),
    (129.79, 14.9, 1.491),
    (-330.39, 13.26, None),
    (254.13, 5.1, 1.805),  # 5
    (73.94, 9.83, None),
    (79.13, 23.16, 1.62),
    (-111.83, 46.41, None),
    (-39.15, 3.5, 1.491),
    (INF, 6.7, None),  # 10
    (INF, 10.38, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-7")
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
