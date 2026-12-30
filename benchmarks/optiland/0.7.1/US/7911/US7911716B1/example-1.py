"""Projection lens, 5 elements, 15.0831 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.76  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2629, 0.0012841, 5.2238e-05, -4.9978e-06, 1.1414e-07, 2.5887e-09, -1.1938e-10, 0.0),
    2: (-4.34425, -0.0010204, 0.00019378, -1.2096e-05, 4.9715e-07, -1.205e-08, 1.2804e-10, 0.0),
    8: (0.0, -0.0019043, 7.5376e-05, -5.1103e-05, 1.3235e-05, -1.5958e-06, 9.4649e-08, -2.2435e-09),
    9: (0.070606, -0.0071111, 0.00050144, -0.00028553, 7.6527e-05, -1.1521e-05, 8.8624e-07, -2.8534e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.59882, 1.946158, 1.631919),  # 1
    (-4.83673, 0.066615, None),
    (60.59833, 1.454517, 1.834),
    (-13.0373, 0.050013, None),
    (INF, 0.0, None),  # 5
    (10.16985, 1.342347, 1.772499),
    (163.0793, 0.60942, None),
    (7.151089, 0.850136, 2.019603),
    (3.495621, 11.616, None),
    (10.65, 3.0, 1.620411),  # 10
    (60.0, 1.190511, None),
    (INF, 0.65, 1.508469),
    (INF, 0.709, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7911716B1/example-1")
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
