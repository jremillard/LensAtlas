"""Camera lens, 7 elements, 8 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.7428199, -0.000519, 1.66e-06, -2.49e-08, 5.58e-11, 1.22e-12, -6.48e-15),
    2: (0.01008412, -0.00211, 7.9e-05, -1.9e-06, 2.9e-08, -2.17e-10, 0.0),
    3: (0.0, 0.000375, 3.57e-06, -4.36e-08, -1.43e-09, -3.2e-11, 0.0),
    4: (0.0, 0.000922, -0.000111, 9.53e-08, 1.25e-07, 2.22e-10, 0.0),
    14: (-25.146264, 0.00114, -3.51e-05, -1.16e-05, 9.47e-07, 0.0, 0.0),
    15: (0.0, -0.00544, 0.000792, -6.03e-05, 2.05e-06, -2.46e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.44, 3.74, 1.661),  # 1
    (7.77, 1.27, None),
    (11.42, 2.94, 1.861),
    (5.11, 1.29, None),
    (10.17, 2.89, 1.841),  # 5
    (3.93, 2.89, None),
    (6.69, 1.05, 1.535),
    (-6.62, 0.62, None),
    (INF, 1.23, None),
    (5.8, 1.14, 1.631),  # 10
    (-5.73, 0.1, None),
    (-4.74, 0.25, 1.859),
    (9.79, 0.11, None),
    (7.71, 1.58, 1.657),
    (-6.3, 1.21, None),  # 15
    (INF, 0.65, 1.56),
    (INF, 1.64, None),
    (INF, 0.3, 1.5),
    (INF, 0.1, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12097805B2/example-1")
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
