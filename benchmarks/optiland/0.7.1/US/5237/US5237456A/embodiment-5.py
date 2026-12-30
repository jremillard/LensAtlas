"""Projection lens for a television tube, 133.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2827.53  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.5954e-08, -7.4753e-12, 1.8701e-15, 3.2032e-21),
    3: (0.0, -3.6755e-07, -5.6833e-12, -2.2046e-14, 2.4472e-18),
    7: (0.0, 4.8342e-08, -6.8339e-12, -6.2994e-15, 1.623e-18),
    11: (0.0, 6.8692e-08, 3.2993e-11, -1.1425e-14, 3.3152e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (115.569, 25.0, 1.49037),  # 1
    (329.71, 2.69, None),
    (94.738, 6.0, 1.49037),
    (91.89, 21.61, None),
    (1476.01, 4.0, 1.58557),  # 5
    (78.085, 26.55, 1.49037),
    (322.36, 1.0, None),
    (113.538, 33.87, 1.58913),
    (-160.161, 31.18, None),
    (-442.04, 10.0, 1.48928),  # 10
    (-131.533, 31.5, None),
    (-65.636, 5.0, 1.62004),
    (-150.0, 15.0, 1.4366),
    (INF, 14.1, 1.55206),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5237456A/embodiment-5")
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
