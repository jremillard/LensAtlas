"""Headset eyepiece, 2 elements, 16.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.84  # no value depends on it
DISTANCE = -2000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.48059e-07, -3.09602e-08, -1.86005e-10, 0.0),
    3: (0.0, 1.1042e-05, -1.23159e-08, 0.0, 0.0),
    5: (-1.13788, -1.09601e-06, -1.7515e-10, -2.63639e-12, 4.72911e-15),
    7: (0.0, 1.1042e-05, -1.23159e-08, 0.0, 0.0),
    9: (-1.13788, -1.09601e-06, -1.7515e-10, -2.63639e-12, 4.72911e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 14.0, None),  # 1
    (-39.352, 2.0, 1.661),
    (-66.497, 1.89, None),
    (INF, 7.83, 1.492),
    (-39.361, -7.83, "mirror"),  # 5
    (INF, -1.89, None),
    (-66.497, 1.89, "mirror"),
    (INF, 7.83, 1.492),
    (-39.361, 1.45, None),
    (INF, 0.7, 1.51633),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12405474B2/example-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
