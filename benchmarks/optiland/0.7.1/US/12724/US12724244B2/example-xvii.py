"""Camera lens, 7 elements, 7.9832 mm, f/1.616. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    13: (199.9985, -0.0021288, 1.4711e-05, -4.2413e-06, -4.4005e-08, 7.2442e-08, -5.9477e-09, -8.8104e-11, 2.36792e-11, -6.28831e-13),
    14: (200.007, -0.0018317, -6.1645e-05, 1.4615e-05, -1.7407e-06, 1.0371e-07, -1.5833e-09, -1.521e-10, 8.20394e-12, -1.21591e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.7827, 1.5, 1.57),  # 1
    (6.1348, 3.8709, None),
    (-8.2394, 1.0, 1.66),
    (15.4081, 1.7962, None),
    (29.3615, 4.4049, 1.57),  # 5
    (-10.1707, 0.0999, None),
    (12.8038, 3.6378, 1.91),
    (38.0283, 5.1905, None),
    (INF, -0.4633, None),
    (11.6272, 5.0515, 1.7),  # 10
    (-7.9302, 1.5018, 1.95),
    (-75.3443, 3.0251, None),
    (101.912, 2.8009, 1.59),
    (256.5227, 0.86, None),
    (INF, 0.5, 1.52),  # 15
    (INF, 1.6, None),
    (INF, 0.5, 1.52),
    (INF, 0.1253, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12724244B2/example-xvii")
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
