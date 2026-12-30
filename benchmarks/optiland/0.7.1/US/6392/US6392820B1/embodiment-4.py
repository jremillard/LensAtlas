"""Composite camera lens with relay, 15 elements, -4.9737 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4
    18: (0.0, -7.242e-06),
    19: (0.0, 7.242e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (206.849, 3.07, 1.51633),  # 1
    (-206.849, 0.1, None),
    (112.397, 1.5, 1.8061),
    (17.827, 6.44, None),
    (435.054, 1.4, 1.6968),  # 5
    (36.456, 0.7, None),
    (25.758, 4.5, 1.80518),
    (116.421, 22.39, None),
    (INF, 1.5, None),
    (58.125, 2.57, 1.70154),  # 10
    (-58.125, 1.46, None),
    (15.35, 2.79, 1.6968),
    (58.481, 0.55, None),
    (-123.305, 5.5, 1.80518),
    (14.523, 5.54, None),  # 15
    (256.227, 2.8, 1.713),
    (-23.537, 32.09, None),
    (32.451, 11.7, 1.51633),
    (-32.451, 65.8, None),
    (11.525, 1.65, 1.6968),  # 20
    (280.0, 0.1, None),
    (5.83, 2.03, 1.6968),
    (42.52, 0.8, None),
    (505.7, 1.05, 1.80518),
    (3.752, 1.0, None),  # 25
    (INF, 0.92, None),
    (-4.624, 1.0, 1.5927),
    (336.653, 2.03, 1.883),
    (-7.871, 0.1, None),
    (14.372, 1.57, 1.804),  # 30
    (-33.385, 1.54, None),
    (INF, 4.16, 1.51633),
    (INF, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 2.042053, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6392820B1/embodiment-4")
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
out["f_photo"] = focal_length(build(ROWS[0:17], first=1))
out["f_relay"] = focal_length(build(ROWS[19:31], first=20))
out["bf_photo"] = None  # this program cannot calculate it
out["m_relay"] = None  # this program cannot calculate it
out["bf_relay"] = None  # this program cannot calculate it
print(json.dumps(out))
