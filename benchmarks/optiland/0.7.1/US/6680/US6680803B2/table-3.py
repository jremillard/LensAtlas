"""Lens that images the field frame onto the mask of a wafer scanner, 3.74x, 193 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 32.95  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2.4978, -4.3481e-08, -7.8594e-14, -2.0935e-17, 8.6082e-23),
    10: (-0.284, -4.1616e-08, -1.1523e-12, -4.8136e-18, -5.8384e-21),
    12: (-0.6222, -3.5043e-08, 1.0875e-12, 2.1557e-16, -3.6907e-21),
    19: (-0.9715, -5.9896e-08, -2.8284e-12, 1.2407e-16, 2.9936e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-38.69, 37.88, 1.5014),  # 1
    (-73.41, 0.9, None),
    (2696.07, 33.32, 1.5014),
    (-191.13, 0.9, None),
    (329.78, 41.98, 1.5603),  # 5
    (-514.77, 28.53, None),
    (334.07, 34.03, 1.5603),
    (-570.33, 161.49, None),
    (INF, 6.0, None),
    (130.2, 30.35, 1.5603),  # 10
    (324.12, 99.95, None),
    (211.39, 11.4, 1.5603),
    (127.1, 230.32, None),
    (INF, 216.9, None),
    (-851.36, 37.33, 1.5603),  # 15
    (-237.99, 0.9, None),
    (133.05, 46.59, 1.5603),
    (275.7, 42.03, None),
    (240.69, 12.0, 1.5603),
    (101.8, 91.62, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6680803B2/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
