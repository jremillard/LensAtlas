"""Projection lens, 20 elements, -6.9 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 28
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.371e-05, -2.364e-07, 5.192e-10, -3.71e-13, -3.717e-16, 9.1204e-19),
    2: (0.0, 1.631e-05, 2.296e-07, -5.662e-09, 5.797e-12, 1.637e-13, -6.2823e-16),
    36: (0.0, -2.317e-05, -4.911e-09, 6.517e-11, -1.291e-13, -2.623e-16, 7.3652e-19),
    37: (0.0, 1.296e-06, -1.537e-08, 8.563e-11, -1.961e-13, 2.242e-16, -1.5633e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.814, 3.92, 1.82),  # 1
    (13.659, 4.35, None),
    (16.654, 3.61, 1.772),
    (8.111, 5.77, None),
    (1050.049, 1.0, 1.805),  # 5
    (13.303, 1.48, None),
    (31.609, 1.87, 1.772),
    (-295.242, 0.5, None),
    (31.218, 13.76, 1.772),
    (-15.179, 0.62, None),  # 10
    (139.551, 1.49, 1.696),
    (-15.54, 1.24, 1.805),
    (10.662, 3.23, 1.563),
    (-26.383, 17.09, None),
    (38.949, 4.5, 1.805),  # 15
    (-107.135, 0.29, None),
    (18.445, 6.02, 1.805),
    (40.195, 19.01, None),
    (-11.729, 1.5, 1.834),
    (-166.339, 2.55, None),  # 20
    (-26.706, 3.98, 1.805),
    (-20.649, 0.5, None),
    (-77.267, 5.0, 1.834),
    (-20.071, 0.5, None),
    (64.062, 2.16, 1.834),  # 25
    (2887.146, 0.5, None),
    (25.054, 2.97, 1.805),
    (46.969, 20.16, None),
    (-13.25, 2.0, 1.487),
    (-10.532, 1.87, None),  # 30
    (-10.068, 2.26, 1.805),
    (25.857, 6.75, 1.651),
    (-27.304, 1.27, None),
    (-213.988, 5.78, 1.487),
    (-29.328, 0.5, None),  # 35
    (-625.0, 10.0, 1.755),
    (-22.19, 2.0, None),
    (INF, 30.0, 1.516),
    (INF, 19.0, 1.805),
    (INF, 3.081369, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9041848B2/example-1")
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
