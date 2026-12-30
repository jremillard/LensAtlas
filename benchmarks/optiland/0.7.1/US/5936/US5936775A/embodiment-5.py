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
    2: (0.0, 0.0005575, 3.122e-06),
    3: (0.0, 0.0001487, 0.0),
    5: (0.0, -3.76e-05, 2.758e-06),
    9: (0.0, 0.0, 1.76e-06),
    11: (0.0, 0.0, -1.96e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.794, 4.0, 1.49176),  # 1
    (-17.088, 5.14, None),
    (-15.0, 3.5, 1.49176),
    (-11.226, 40.65, None),
    (11.858, 3.5, 1.49176),  # 5
    (-6.116, 0.09, None),
    (-6.0, 1.6, 1.80518),
    (-10.852, 38.22, None),
    (170.011, 3.5, 1.49176),
    (-14.301, 0.5, None),  # 10
    (18.062, 3.5, 1.49176),
    (-72.678, 18.81, None),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5936775A/embodiment-5")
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
