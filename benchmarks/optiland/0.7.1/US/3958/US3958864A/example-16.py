"""Camera lens, 11 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    17: (-1.0, -0.1645779),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.5, 0.085, 1.717),  # 1
    (0.91, 0.475, None),
    (-3.5, 0.06, 1.621),
    (159.0, 0.21, None),
    (-26.909, 0.12, 1.788),  # 5
    (-2.4, 0.1636, None),
    (0.9097, 0.0708, 1.788),
    (0.669, 0.32548, None),
    (1.067, 0.305, 1.744),
    (-0.9097, 0.079, 1.58),  # 10
    (15.9, 0.0754, None),
    (-6.885, 0.108, 1.57),
    (-1.955, 0.1706, None),
    (-0.992, 0.223, 1.733),
    (-1.067, 0.06, 1.823),  # 15
    (2.088, 0.05, None),
    (26.909, 0.11, 1.788),
    (-1.207, 0.001, None),
    (-3.004, 0.09591, 1.788),
    (-1.06212, 1.3451, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-16")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
