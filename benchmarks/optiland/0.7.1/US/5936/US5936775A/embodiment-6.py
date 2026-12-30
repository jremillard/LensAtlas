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
    2: (0.0, 0.000747, -4.52e-06),
    4: (0.0, -7.5e-05, 1.013e-05),
    8: (0.0, -0.0002733, -4e-06),
    10: (0.0, -8.49e-05, 3.22e-07),
    13: (0.0, 8.49e-05, -3.22e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.652, 4.0, 1.49176),  # 1
    (-12.025, 6.2, None),
    (-18.483, 3.5, 1.49176),
    (-8.15, 35.4, None),
    (11.97, 3.5, 1.6968),  # 5
    (-11.97, 1.6, 1.78472),
    (70.16, 5.2, None),
    (8.0, 3.5, 1.49176),
    (15.898, 28.8, None),
    (-42.954, 3.5, 1.49176),  # 10
    (-10.866, 0.5, None),
    (10.866, 3.5, 1.49176),
    (42.954, 18.29, None),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5936775A/embodiment-6")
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
out["f_II"] = focal_length(build(ROWS[4:9], first=5))
out["f_c"] = focal_length(build(ROWS[2:4], first=3))
print(json.dumps(out))
