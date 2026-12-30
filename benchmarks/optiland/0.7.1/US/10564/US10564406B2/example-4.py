"""Endoscope objective, 6 elements, 0.647 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.16214, -0.071307, 0.052423),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.5668, 0.25, 1.8061),  # 1
    (0.6392, 0.3715, None),
    (2.2797, 0.9638, 2.0033),
    (INF, 0.03, None),
    (INF, 0.3, 1.523),  # 5
    (INF, 0.03, None),
    (INF, 0.045, None),
    (-1.1913, 0.5576, 2.0033),
    (-1.1881, 0.04, None),
    (3.5003, 0.6, 1.51633),  # 10
    (-2.2785, 0.04, None),
    (2.0606, 0.3, 1.92286),
    (0.7289, 0.65, 1.72916),
    (-2.9369, 0.2335, None),
    (INF, 0.4, 1.51633),  # 15
    (INF, 0.5, 1.5051),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564406B2/example-4")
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
