"""Collimator and plastic lens for optical discs, NA 0.5, for one laser wavelength jump. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.57  # no value depends on it
DISTANCE = 6.5012  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.71592, 0.0010355, -3.2119e-05, -1.4308e-06, -4.1876e-07),
    12: (-24.44, -0.00081581, 2.8932e-05, -8.6505e-08, 5.8929e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.50974),  # 1
    (INF, 2.0, None),
    (-21.00203, 1.5, 1.7603),
    (-7.07861, 0.2, None),
    (22.86752, 1.0, 1.78268),  # 5
    (4.95156, 2.8, 1.7603),
    (-16.85726, 2.1183, None),
    (-11.95837, 1.0, 1.78268),
    (4.95005, 2.3, 1.7603),
    (-47.75759, 10.0, None),  # 10
    (2.76, 3.1, 1.48491),
    (-6.66, 1.0, None),
    (INF, 1.2, 1.50974),
    (INF, 1.060103, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4909616A/embodiment")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_collimator"] = focal_length(build(ROWS[2:10], first=3))
out["f_objective"] = focal_length(build(ROWS[10:12], first=11))
print(json.dumps(out))
