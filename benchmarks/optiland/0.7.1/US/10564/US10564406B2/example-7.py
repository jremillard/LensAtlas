"""Endoscope objective, 6 elements, 0.749 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.037  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.083469, -0.04441, 0.039131),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.4324, 0.3126, 1.8061),  # 1
    (0.6524, 0.5442, None),
    (1.8152, 0.5699, 1.84666),
    (INF, 0.0734, None),
    (INF, 0.3604, 1.52134),  # 5
    (INF, 0.03, None),
    (INF, 0.045, None),
    (-1.3459, 0.5837, 1.84666),
    (-1.2341, 0.034, None),
    (2.9042, 0.7599, 1.72916),  # 10
    (-0.8862, 0.3028, 1.92286),
    (-2.4801, 0.0924, None),
    (2.1358, 0.5495, 1.755),
    (4.6796, 0.3801, None),
    (INF, 0.4, 1.51633),  # 15
    (INF, 0.5, 1.5051),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564406B2/example-7")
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
