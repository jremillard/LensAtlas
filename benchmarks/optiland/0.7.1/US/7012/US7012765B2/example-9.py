"""Camera lens, 4 elements, 4.66 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.42352, 0.0014799, 0.0029845, -0.0037511, 0.0, 0.0),
    2: (-8.7426, -0.011864, -0.020725, 0.009042, 0.0, 0.0),
    4: (5.3912, -0.0085329, -0.037468, 0.077046, 0.0, 0.0),
    5: (50.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-32.84, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-2.9748, -0.069995, 0.023489, -0.0048834, 2.4773e-05, 0.00019653),
    8: (-18.687, -0.04085, 0.013255, -0.0022647, 0.00014861, -2.7003e-06),
    9: (-5.4074, -0.037739, 0.0081004, -0.001147, 7.0957e-05, -1.7831e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.552, 1.0, 1.58913),  # 1
    (18.403, 0.27, None),
    (INF, 0.53, None),
    (-2.445, 0.7, 1.583),
    (-10.293, 0.12, None),  # 5
    (-6.143, 1.4, 1.5318),
    (-1.162, 0.1, None),
    (4.026, 0.83, 1.583),
    (1.237, 0.8, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.7547628, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-9")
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
