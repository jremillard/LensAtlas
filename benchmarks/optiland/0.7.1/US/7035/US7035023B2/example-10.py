"""Miniature camera lens, 3 elements, 4.501 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.23811, -0.0889097, 0.0572772, -0.439155, 0.367743),
    3: (-4.42579, -0.230878, 0.211768, -0.336818, 0.181188),
    4: (-2.81268, -0.0524869, 0.11361, -0.27695, 0.211041),
    5: (-27.2034, 0.042788, 0.00938861, -0.00957823, 0.00325755),
    6: (-6.21575, -0.000163149, -0.000348201, -0.000291717, 3.59434e-05),
    7: (14.4403, 0.000755552, -0.00215347, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (2.842, 1.25, 1.583126),
    (-1.083, 0.28, None),
    (-0.764, 1.0, 1.81474),
    (-6.085, 0.33, None),  # 5
    (1.796, 1.5, 1.49171),
    (24.414, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 0.941846, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-10")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
