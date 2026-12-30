"""Wide-angle lens, 5 elements, 2.79 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-60.926, -0.00011758, -3.2068e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-0.4121, -0.0030105, -9.352e-05, -1.4888e-05, 0.0, 0.0, 0.0),
    3: (-0.23156, -0.0013881, -0.00038174, -0.00039258, -1.2104e-06, 0.0, 0.0),
    4: (13.042, 0.0016608, -0.0037964, 0.0010437, -9.9914e-05, 0.0, 0.0),
    6: (53.471, -0.13779, 0.05748, -0.094097, 0.08399, -0.029337, -0.0030221),
    7: (-13.778, 0.0024339, -0.03335, 0.025463, -0.0079917, 0.00070952, 0.0),
    8: (9.9342, 0.002018, -0.0080992, 0.0028737, -0.00080728, 1.3842e-05, 0.0),
    9: (-2.4617, 0.0061933, -0.015833, 0.0056984, -0.00034877, -0.00026727, 4.8103e-05),
    10: (-8.432, -0.035917, -0.00044755, 0.003233, -0.00087161, 7.6837e-05, 0.0),
    11: (-4.1695, -0.04644, 0.010937, -0.0015504, 0.00010155, -2.2314e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-74.768, 0.8, 1.544),  # 1
    (2.945, 4.144, None),
    (2.068, 1.0, 1.566),
    (17.018, 0.833, None),
    (INF, 0.625, None),  # 5
    (11.358, 0.451, 1.634),
    (2.372, 0.102, None),
    (5.881, 1.802, 1.566),
    (-1.655, 0.1, None),
    (1.965, 0.403, 1.634),  # 10
    (1.168, 1.2, None),
    (INF, 0.3, 1.516),
    (INF, 0.802, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8792185B2/example-9")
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
