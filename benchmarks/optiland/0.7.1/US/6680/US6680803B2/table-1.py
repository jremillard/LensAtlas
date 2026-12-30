"""Lens group that lights the mask of a wafer scanner, 193 nm, 488 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.613, -9.1133e-09, 1.0931e-12, -1.1885e-16, 4.3105e-21),
    4: (-3.5118, 2.6731e-08, -1.1221e-12, 7.9601e-17, -4.1294e-21),
    11: (0.0, -5.5586e-08, 4.358e-12, -1.9413e-16, 2.391e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.59, None),  # 1
    (260.32, 39.87, 1.5603),
    (567.25, 135.51, None),
    (234.09, 15.0, 1.5603),
    (180.39, 259.04, None),  # 5
    (INF, 206.08, None),
    (1539.49, 38.23, 1.5603),
    (-306.69, 52.29, None),
    (130.37, 52.39, 1.5603),
    (844.68, 15.14, None),  # 10
    (INF, 5.86, 1.5603),
    (100.69, 79.74, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6680803B2/table-1")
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
lens = build(ROWS)
out["image"] = focus(lens)
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
