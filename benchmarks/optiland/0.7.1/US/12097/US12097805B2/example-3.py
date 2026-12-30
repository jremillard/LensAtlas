"""Camera lens, 7 elements, 14.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.73  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.4951006, -0.000228, 2.47e-06, -2.16e-08, 6.87e-11, -5.44e-14),
    2: (3.304494, -0.000453, 1.05e-05, -1.46e-07, 1.04e-09, -2.86e-12),
    14: (0.0, -0.00205, 0.000268, -2.65e-05, 1.2e-06, -2.04e-08),
    15: (0.0, -0.0118, 0.000986, -4.88e-05, 1.25e-06, -1.23e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.3, 4.54, 1.861),  # 1
    (29.93, 2.11, None),
    (-78.81, 1.05, 1.963),
    (41.3, 2.25, None),
    (-54.67, 0.88, 1.963),  # 5
    (56.88, 3.51, None),
    (-99.86, 3.23, 1.923),
    (-17.38, 10.33, None),
    (INF, 0.84, None),
    (8.26, 2.011795757, 1.628),  # 10
    (-6.64, 0.64, None),
    (-5.36, 0.31, 1.946),
    (-48.45, 1.56, None),
    (9.8, 4.48, 1.583),
    (-1000.0, 0.96, None),  # 15
    (INF, 1.3, 1.516),
    (INF, 1.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12097805B2/example-3")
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
