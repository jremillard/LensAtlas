"""Camera lens, 7 elements, 1.9 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00016521, 3.295791e-06, -5.704228e-07, 1.523762e-08),
    4: (-1.0, 0.002143847, 8.511204e-05, 3.36009e-06, -2.523962e-07),
    7: (0.0, 0.000426925, 4.238474e-05, 0.0, 0.0),
    8: (0.0, 0.0008867001, 6.505277e-05, 0.0, 0.0),
    13: (0.0, -0.002658305, 6.127894e-05, -4.127637e-06, -2.994694e-07),
    14: (0.0, 0.001489622, -3.994775e-05, 2.102051e-07, -3.535486e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.951, 1.0, 1.835),  # 1
    (5.923, 2.17, None),
    (9.828, 0.8, 1.74),
    (3.0, 4.11, None),
    (-4.396, 2.48, 1.687),  # 5
    (-9.01, 0.1, None),
    (6.05, 1.32, 1.813),
    (42.854, 0.5, None),
    (INF, 2.39, None),
    (5.332, 2.05, 1.593),  # 10
    (-3.947, 0.4, 1.847),
    (10.859, 0.42, None),
    (5.677, 2.56, 1.69),
    (-6.858, 3.07, None),
    (INF, 0.3, 1.517),  # 15
    (INF, 0.3, None),
    (INF, 0.5, 1.517),
    (INF, 0.54, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9983389B2/embodiment-8")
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
