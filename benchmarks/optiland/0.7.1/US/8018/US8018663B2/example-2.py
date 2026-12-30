"""Camera lens, 9 elements, 5.9 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.41935, -5.4208e-05, -2.48263e-05, 7.57412e-07, -2.30755e-08),
    15: (0.0, -0.000394481, 7.14419e-07, 6.43089e-08, -2.58953e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.229, 1.2, 1.713),  # 1
    (6.993, 2.34, None),
    (11.666, 1.46, 1.51633),
    (5.0, 13.88, None),
    (12.778, 2.42, 1.8061),  # 5
    (-8.157, 0.8, 1.85026),
    (-32.381, 2.55, None),
    (INF, 3.0, None),
    (15.291, 2.12, 1.497),
    (-6.828, 0.8, 1.68893),  # 10
    (-548.914, 0.63, None),
    (-9.532, 0.8, 1.71736),
    (12.818, 1.94, 1.83481),
    (-39.742, 0.1, None),
    (24.958, 1.95, 1.76802),  # 15
    (-13.517, 6.19, None),
    (INF, 1.24, 1.5168),
    (INF, 0.595739, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8018663B2/example-2")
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
