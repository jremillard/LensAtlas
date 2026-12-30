"""Miniature camera lens, 5 elements, 2.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-39.9156, -0.58978, 7.0649, -119.05, 1197.4, -7743.2, 31914.0, -79937.0, 109970.0, -63524.0),
    3: (93.921, 0.070895, -4.4775, -91.856, 944.16, -4181.8, 10890.0, -17168.0, 15014.0, -5543.1),
    4: (-99.0022, 1.3333, -6.1182, -66.335, 578.12, -1951.6, 3621.8, -3912.4, 2318.8, -584.76),
    5: (3.6238, 0.91592, 2.2162, -32.969, 144.96, -368.74, 582.2, -557.16, 294.36, -65.528),
    6: (-1.3973, -0.30573, 0.019898, -5.6401, 34.206, -89.544, 124.82, -96.622, 39.434, -6.6662),
    7: (-3.9401, -0.11511, 0.3684, -5.1326, 21.454, -45.541, 55.767, -40.103, 15.844, -2.6704),
    8: (1.5974, 0.40875, 0.54593, -1.9558, 0.71719, 5.332, -10.729, 9.2828, -3.9431, 0.67156),
    9: (-2.7504, -0.20127, 0.38874, -0.93632, 1.8899, -2.099, 0.89824, 0.34943, -0.4541, 0.11534),
    10: (-0.5753, -0.74893, 1.4759, -3.4879, 5.758, -6.2984, 4.4165, -1.8961, 0.45111, -0.045324),
    11: (-3.859, -0.077496, -0.099233, 0.22714, -0.24454, 0.15683, -0.061838, 0.014651, -0.0019162, 0.00010652),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.18, None),  # 1
    (6.2242, 0.3453, 1.55),
    (8.9564, 0.026, None),
    (18.5694, 0.2763, 1.55),
    (-2.3866, 0.025, None),  # 5
    (1.214, 0.21, 1.68),
    (1.0954, 0.2718, None),
    (-1.9105, 0.85, 1.55),
    (-0.6607, 0.022, None),
    (1.0956, 0.3463, 1.68),  # 10
    (0.5308, 0.5623, None),
    (INF, 0.21, 1.52),
    (INF, 0.3282, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12399348B2/example-7")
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
