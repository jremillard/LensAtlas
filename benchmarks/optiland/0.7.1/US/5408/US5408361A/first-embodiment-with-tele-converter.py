"""Viewfinder with a tele converter of two lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.049, -7.25e-05, -9.19e-07, 7.03e-10),
    8: (-0.18, -7.21e-05, 4.01e-06, 1.91e-06),
    9: (-0.518, -6.29e-05, 9.17e-05, 8.11e-07),
    14: (2.328, 0.000613, 7.96e-06, 0.0),
    17: (-29.343, 0.000245, -3.88e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.063, 2.69, 1.49154),  # 1
    (-27.373, 1.585, None),
    (9.5, 1.518, 1.49154),
    (75.348, 1.843, None),
    (18.0, 1.355, 1.585),  # 5
    (4.686, 1.986, None),
    (14.004, 1.04, 1.49154),
    (4.418, 2.82, None),
    (-4.938, 1.03, 1.49154),
    (-9.726, 0.263, None),  # 10
    (10.101, 2.13, 1.49154),
    (-29.529, 3.58, None),
    (17.798, 2.52, 1.49154),
    (-13.587, 0.67, None),
    (INF, 14.79, 1.49154),  # 15
    (INF, 4.787, None),
    (14.981, 27.5, 1.49154),
    (INF, 0.3, None),
    (36.904, 2.2, 1.49154),
    (-19.251, 15.0, None),  # 20
    (INF, 0.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5408361A/first-embodiment-with-tele-converter")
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
out["fobj"] = focal_length(build(ROWS[0:14], first=1))
out["fc_1"] = focal_length(build(ROWS[2:4], first=3))
out["fc_2"] = focal_length(build(ROWS[4:6], first=5))
print(json.dumps(out))
