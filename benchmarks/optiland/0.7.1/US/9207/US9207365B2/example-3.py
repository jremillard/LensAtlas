"""Miniature camera lens, 4 elements, 4.89 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.10559837, 0.01790709, -0.01092953, 0.00179489, -0.00249962, -0.00047405, -0.00030073),
    2: (-2500.419876, -0.06338023, -0.01795624, 0.01539966, -0.00404648, -0.00055268, 0.0),
    3: (2.80849001, -0.06895896, 0.01016882, -0.03499867, 0.05620004, -0.02629145, 0.00413838),
    4: (-0.38744864, 0.002211225, 0.00588465, -0.00932198, 0.00594414, 0.00727966, -0.00340137),
    5: (11.97621036, 0.05769052, -0.01962753, 0.01430996, -0.0057053, 0.00032445, 0.00021721),
    6: (-6.03303296, -0.01901123, 0.01957884, 0.00178096, -0.00139782, -2.293e-05, 2.969e-05),
    7: (152.03688902, -0.0728568, 0.00886396, 0.00422735, -0.00155662, 0.00019118, -7.35e-06),
    8: (-6.5576775, -0.04916767, 0.01335533, -0.00326096, 0.00041292, -2.112e-05, -5.2321e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.15005, 0.95372, 1.52305),  # 1
    (44.43164, 0.16829, None),
    (5.81997, 0.47848, 1.63193),
    (3.33123, 0.84775, None),
    (-5.52235, 0.85386, 1.54414),  # 5
    (-1.7809, 0.18307, None),
    (29.64786, 0.8683, 1.53438),
    (1.76169, 0.9261, None),
    (INF, 0.15, 1.45844),
    (INF, 0.3, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9207365B2/example-3")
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
