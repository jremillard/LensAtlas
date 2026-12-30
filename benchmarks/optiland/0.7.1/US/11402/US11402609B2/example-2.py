"""Wide-angle lens, 4 elements, 2.38 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-6.13628, 0.00355948, -0.000157445, 2.70385e-06, -1.41667e-08),
    4: (-1.50056, 0.00572369, -8.99683e-05, -5.54533e-06, 2.76795e-07),
    8: (0.297397, -0.000541806, 3.01951e-07, 3.88254e-07, -3.56819e-08),
    9: (-0.746456, 0.00130352, -4.45592e-06, 4.03728e-07, -2.19383e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.213, 0.8, 1.9109),  # 1
    (5.656, 3.153, None),
    (10.382, 0.8, 1.6172),
    (4.495, 8.937, None),
    (INF, 0.6, None),  # 5
    (10.312, 1.916, 1.9109),
    (-119.476, 2.463, None),
    (7.476, 2.385, 1.535),
    (-14.003, 2.5, None),
    (INF, 0.3, 1.5163),  # 10
    (INF, 2.0, None),
    (INF, 0.5, 1.5163),
    (INF, 0.895, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11402609B2/example-2")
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
