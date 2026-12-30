"""Camera lens, 8 elements, 5.95 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.00044138, -8.9004e-06, -1.8901e-07, -2.0482e-09, -3.615e-11, -2.1958e-14, 8.93836e-15, -1.9534e-15),
    14: (0.0, -0.00034075, 1.05e-06, 9.7822e-09, -1.1862e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.546, 1.51, 1.43875),  # 1
    (7.305, 2.83, None),
    (16.133, 1.13, 1.51633),
    (5.011, 9.91, None),
    (15.571, 1.87, 1.816),  # 5
    (INF, 7.45, None),
    (INF, 3.7, None),
    (INF, 1.89, 1.497),
    (-7.542, 1.33, 1.72047),
    (-26.005, 0.1, None),  # 10
    (9.634, 1.05, 1.834),
    (6.84, 2.09, 1.497),
    (139.168, 2.02, None),
    (39.054, 1.79, 1.497),
    (-14.913, 2.13, None),  # 15
    (INF, 1.5, 1.54892),
    (INF, 7.696695, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369030B2/example-14")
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
