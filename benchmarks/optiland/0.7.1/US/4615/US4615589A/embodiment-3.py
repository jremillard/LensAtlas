"""Projection lens for a television tube, F/0.91, 42 degrees. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.6698e-07, 1.50245e-11, -1.28204e-14, -6.59436e-20),
    2: (0.0, 4.79662e-08, 1.64343e-11, -9.48377e-15, 1.65452e-18),
    5: (0.0, -2.39095e-06, 2.7099e-09, -7.72658e-13, 2.16729e-16),
    6: (0.0, -1.16709e-06, 6.06623e-10, -1.79295e-13, 4.14666e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.78, 26.44, 1.493),  # 1
    (-2018.23, 70.8, None),
    (92.07, 21.15, 1.591),
    (-172.79, 29.1, None),
    (-48.6, 5.29, 1.493),  # 5
    (236.13, 12.95, None),
    (INF, 8.26, 1.507),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4615589A/embodiment-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
