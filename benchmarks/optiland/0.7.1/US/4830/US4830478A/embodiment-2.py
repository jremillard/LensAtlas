"""Projection television lens, 100 mm F/1.05, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2090.958  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -7.4684e-07, -6.7704e-11, -1.5611e-14, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 3.2623e-07, 1.3869e-11, -4.3753e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -7.2608e-07, 3.3164e-09, -2.4835e-12, 8.6127e-16, 8.8523e-20, 3.0302e-23, 4.3724e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (111.76, 18.07, 1.491),  # 1
    (1403.64, 13.37, None),
    (151.86, 10.31, 1.491),
    (INF, 10.12, None),
    (193.09, 4.6, 1.805),  # 5
    (73.66, 7.67, None),
    (83.74, 22.69, 1.62),
    (-94.33, 43.36, None),
    (-39.85, 3.48, 1.491),
    (INF, 8.8, None),  # 10
    (INF, 10.31, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-2")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
