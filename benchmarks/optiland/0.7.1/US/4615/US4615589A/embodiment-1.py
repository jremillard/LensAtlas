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
    1: (0.0, -2.56356e-07, 3.2371e-12, -1.40243e-14, -1.90278e-19),
    2: (0.0, 5.60182e-08, 5.47599e-12, -1.03727e-14, 1.66821e-18),
    5: (0.0, -2.31446e-06, 2.62445e-09, -8.12212e-13, 2.75048e-16),
    6: (0.0, -1.27916e-06, 6.26591e-10, -2.09727e-13, 4.68662e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.31, 26.32, 1.493),  # 1
    (-11224.0, 68.67, None),
    (93.71, 21.05, 1.591),
    (-177.51, 31.51, None),
    (-47.6, 5.26, 1.493),  # 5
    (285.62, 13.13, None),
    (INF, 8.26, 1.507),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4615589A/embodiment-1")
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
