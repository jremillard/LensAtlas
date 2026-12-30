"""Projection lens, 6 elements, 46.311 mm, f/4.84. Optiland 0.7.1.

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
DISTANCE = 912.8285  # of the object

ASPHERES = {  # surface: K, A4, A6
    10: (0.3893, -1.637e-06, 7.665e-10),
    11: (0.0, 2e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (239.568, 3.0, 1.58913),  # 1
    (32.164, 10.7, None),
    (-102.457, 3.0, 1.51633),
    (102.457, 21.8, None),
    (-131.0, 6.0, 1.72825),  # 5
    (-58.0, 95.46, None),
    (88.2, 2.5, 1.72825),
    (40.4, 8.0, 1.51633),
    (-72.48, 153.06, None),
    (56.972, 6.6, 1.49176),  # 10
    (INF, 9.848438, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5278698A/embodiment-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["img"] = focus(lens)
out["f_front"] = focal_length(build(ROWS[0:9], first=1))
print(json.dumps(out))
