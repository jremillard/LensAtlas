"""Wide-angle camera lens without ghost images, f/2.9, example 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00212, -0.0001581, 5.724e-06, -7.703e-08),
    4: (0.0, -0.000309, 1.417e-06, -5.268e-05, 0.0),
    11: (0.0, -0.00164, -2.525e-05, 0.0, 0.0),
    12: (0.0, 0.000506, -7.576e-06, 1.783e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.25, 1.0, 1.73),  # 1
    (4.161, 3.0, None),
    (-22.981, 1.0, 1.54),
    (3.163, 0.949, None),
    (8.614, 3.446, 1.923),  # 5
    (-100.33, 1.023, None),
    (INF, 0.892, None),
    (16.438, 3.491, 1.729),
    (-3.333, 0.5, 1.923),
    (-7.066, 0.1, None),  # 10
    (INF, 1.918, 1.53),
    (-5.212, 5.5, None),
    (INF, 0.5, 1.516),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-11")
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
