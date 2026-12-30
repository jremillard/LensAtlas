"""Camera lens, 4 elements, 5.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.24767, 0.0048349, 0.0033192, -0.0012695, 0.0, 0.0),
    2: (96.745, -0.0085463, -0.0046499, -0.0077898, 0.0, 0.0),
    4: (2.4215, 0.0079705, -0.011964, 0.021808, 0.0, 0.0),
    5: (18.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (15.813, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.1703, -0.038056, 0.0076087, -0.0011375, 0.00022891, -1.2656e-05),
    8: (-4.8111, -0.029258, 0.0059602, -0.00056381, 2.7513e-05, -5.1591e-07),
    9: (-5.2861, -0.021571, 0.0023485, -0.00018673, 1.0756e-05, -2.2792e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.477, 1.1, 1.5318),  # 1
    (11.243, 0.19, None),
    (INF, 0.74, None),
    (-2.18, 0.68, 1.583),
    (-7.412, 0.2, None),  # 5
    (-9.67, 1.54, 1.5318),
    (-1.437, 0.1, None),
    (4.144, 0.88, 1.5318),
    (1.52, 0.8, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),
    (INF, 1.071863, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-7")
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
