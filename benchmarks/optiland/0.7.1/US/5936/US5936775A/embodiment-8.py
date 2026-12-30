"""Viewfinder with real image. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.001095, 1.088e-06),
    4: (0.0, 0.002616, -7.289e-05),
    5: (0.0, -1.54e-05, 2.851e-06),
    9: (0.0, 0.0001886, -2.509e-06),
    12: (0.0, -0.0001886, 2.509e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.505, 4.0, 1.49176),  # 1
    (-11.587, 15.34, None),
    (13.391, 3.5, 1.49176),
    (-46.253, 27.26, None),
    (11.867, 3.5, 1.49176),  # 5
    (-6.485, 0.09, None),
    (-6.345, 1.6, 1.80518),
    (-11.903, 41.41, None),
    (692.53, 3.5, 1.49176),
    (-16.412, 0.5, None),  # 10
    (16.412, 3.5, 1.49176),
    (-692.53, 22.55, None),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5936775A/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_II"] = focal_length(build(ROWS[4:8], first=5))
out["f_c"] = focal_length(build(ROWS[2:4], first=3))
print(json.dumps(out))
