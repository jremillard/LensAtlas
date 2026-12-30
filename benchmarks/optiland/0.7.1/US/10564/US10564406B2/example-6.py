"""Endoscope objective, 6 elements, 0.832 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.061119, -0.030314, 0.024111),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.9113, 0.2875, 1.8061),  # 1
    (0.7315, 0.7068, None),
    (2.1993, 0.5667, 1.84666),
    (INF, 0.0546, None),
    (INF, 0.3696, 1.523),  # 5
    (INF, 0.0547, None),
    (INF, 0.0805, None),
    (-1.3843, 0.6377, 1.84666),
    (-1.328, 0.0454, None),
    (3.1708, 0.8531, 1.72916),  # 10
    (-1.0147, 0.3451, 1.92286),
    (-3.1859, 0.1151, None),
    (2.5296, 0.5493, 1.755),
    (9.7889, 0.6041, None),
    (INF, 0.4483, 1.51633),  # 15
    (INF, 0.4025, 1.5051),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564406B2/example-6")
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
