"""Headset eyepiece, 3 elements, 19.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.98  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -2.3306e-05, -2.6725e-07, 1.9968e-09, -2.361e-11, -4.9339e-14, 1.9228e-15, -1.1411e-17),
    3: (0.0, -0.00019255, 1.4129e-06, -3.9152e-09, -2.9871e-11, 3.8751e-14, 8.2701e-16, 0.0),
    4: (0.0, -0.00019255, 1.4129e-06, -3.9152e-09, -2.9871e-11, 3.8751e-14, 8.2701e-16, 0.0),
    5: (0.0, -3.5158e-05, 1.2565e-07, -4.6121e-10, -4.1219e-12, 8.8672e-15, 1.041e-16, -4.7844e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (-87.167, 7.762, 1.544),
    (-16.051, 0.0, None),
    (-16.051, 2.0, 1.645),
    (-23.678, 0.1, None),  # 5
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),
    (INF, 12.638, 1.544),
    (-81.316, -12.638, "mirror"),  # 10
    (INF, -0.1, 1.533),
    (INF, -0.1, 1.533),
    (INF, 0.1, "mirror"),
    (INF, 0.1, 1.533),
    (INF, 12.638, 1.544),  # 15
    (-81.316, 1.0, None),
    (INF, 0.1, 1.533),
    (INF, 0.1, 1.533),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12411334B2/embodiment-7")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
