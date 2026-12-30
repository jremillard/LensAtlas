"""Endoscope objective, 6 elements, 0.726 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.036  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.12173, -0.056561, 0.067563),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.2851, 0.25, 1.8061),  # 1
    (0.639, 0.595, None),
    (1.961, 0.6, 2.0033),
    (INF, 0.03, None),
    (INF, 0.3, 1.52134),  # 5
    (INF, 0.03, None),
    (INF, 0.045, None),
    (-1.02, 0.6, 2.0033),
    (-1.132, 0.16, None),
    (4.021, 0.65, 1.72916),  # 10
    (-0.856, 0.3, 1.92286),
    (-2.297, 0.06, None),
    (1.354, 0.48, 1.51633),
    (6.202, 0.408, None),
    (INF, 0.4, 1.51633),  # 15
    (INF, 0.35, 1.51633),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564406B2/example-1")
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
