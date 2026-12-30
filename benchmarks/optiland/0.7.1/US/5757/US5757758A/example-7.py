"""Optical disc lens or collimator, 3 elements, 4.0507 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 635.0  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-4.5063, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.80094, 0.0, 3.45e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.75, -0.0025458, 0.0095788, -0.00092962, -0.00034608, 0.0, 0.0003447, 0.0, -2.2401e-05),
    4: (-22.576, 0.00091968, 0.022135, -0.0051943, -0.0037996, 0.0, 0.0012559, 0.0, -0.00022579),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.437, 2.0, 1.49005),  # 1
    (-12.283, 5.0, None),
    (1.949, 2.6, 1.49005),
    (-6.451, 1.24, None),
    (INF, 0.6, 1.58),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5757758A/example-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["f12"] = focal_length(build(ROWS[0:2], first=1))
out["f34"] = focal_length(build(ROWS[2:4], first=3))
print(json.dumps(out))
