"""Camera lens, 17 elements, 34.31 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.78328e-06, -2.4407e-09, -1.84376e-12, 1.12712e-15, -9.41946e-18),
    28: (0.0, -7.39139e-06, 1.74471e-09, -2.63497e-11, 7.34882e-14, -8.94415e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (80.638, 3.65, 1.58313),  # 1
    (27.99, 10.97, None),
    (-300.298, 2.0, 1.48749),
    (47.192, 3.85, None),
    (191.015, 4.6, 1.91082),  # 5
    (-97.757, 3.9, None),
    (-45.409, 1.84, 1.5927),
    (122.533, 2.85, None),
    (61.121, 8.0, 1.883),
    (-78.649, 0.15, None),  # 10
    (-1091.422, 7.15, 1.43387),
    (-37.396, 0.01, 1.5),
    (-37.462, 1.8, 1.673),
    (-105.779, 7.25, None),
    (41.729, 5.51, 1.91082),  # 15
    (8447.144, 0.6, None),
    (154.585, 4.4, 1.59349),
    (-65.857, 1.56, 1.738),
    (29.779, 5.83, None),
    (INF, 7.13, None),  # 20
    (-22.3, 4.25, 1.497),
    (-17.289, 0.02, 1.5),
    (-17.302, 1.5, 1.69895),
    (-52.827, 0.19, None),
    (93.554, 7.4, 1.59522),  # 25
    (-33.188, 0.0, 2.19192),
    (-33.188, 0.15, None),
    (-100.115, 4.43, 1.854),
    (-41.598, 39.006259, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10712524B2/example-1")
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
