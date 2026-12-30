"""Optical disc lens or collimator, 2 elements, 11.429 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1  # not given in the patent
EPD = 0.57  # no value depends on it
DISTANCE = 12.075  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.1687, -0.0001164, 0.0, 0.0, 0.0),
    2: (-0.70223, 6.3933e-05, -8.9553e-07, -1.374e-08, 0.0),
    3: (-0.83677, 0.0050721, 0.0003249, 2.1134e-05, -3.966e-06),
    4: (-22.549, 0.012798, -0.0050484, 0.0010383, -9.0999e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.965, 2.0, 1.4981),  # 1
    (-7.055, 10.0, None),
    (2.165, 2.6, 1.4981),
    (-8.48, 1.57, None),
    (INF, 0.6, 1.58),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5966362A/example-15")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
