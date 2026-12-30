"""Dot projector lens, 2 lenses, 3.39 mm, NA 0.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0265, 0.066779, -0.21533, 0.67938, -3.4057, 6.8954, -3.9692, -4.5296),
    2: (0.3806, 0.67146, -0.63408, 25.15, -131.73, 63.999, 2852.9, -8040.9),
    3: (11.6217, -0.066496, -0.10255, 1.5182, -16.356, 85.757, -220.34, 233.36),
    4: (0.0213, 0.02174, 0.021568, 0.00081556, 0.00074412, 0.11502, -0.15533, 0.11233),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8018, 0.6483, 1.79),  # 1
    (0.7373, 1.1871, None),
    (-2.1719, 1.0644, 1.49),
    (-0.9717, 0.05, None),
    (INF, 1000.0, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11143843B2/example-1")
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
