"""Camera lens, 7 elements, 22.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -8.2634e-05, -2.3878e-06, 6.8109e-08, -9.4678e-10, 0.0),
    11: (1.06147, 0.00012882, -3.0284e-07, 3.6928e-08, -5.2978e-10, 4.0709e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.0, 1.0, 1.5163),  # 1
    (16.016, 0.1, None),
    (12.087, 1.5, 1.90366),
    (19.4401, 0.61, None),
    (INF, 3.35, None),  # 5
    (-180.049, 3.02, 1.883),
    (-7.822, 0.8, 1.92286),
    (-17.146, 3.18, None),
    (-12.171, 0.8, 1.61293),
    (19.617, 4.98, 1.8514),  # 10
    (-13.785, 3.0, None),
    (-19.2046, 1.2, 1.4875),
    (38.4397, 9.53, None),
    (INF, 1.3, 1.5168),
    (INF, 0.492455, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9297983B2/example-1")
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
