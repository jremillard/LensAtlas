"""Wide-angle projection lens for a mirror chip, 10.3 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.137677, 8.83366e-07, -5.01245e-10, -7.21272e-13, 1.09215e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.749, 5.3, 1.5891),  # 1
    (47.1267, 8.5424, None),
    (57.1177, 4.0, 1.5251),
    (29.8856, 25.3512, None),
    (-347.055, 3.0, 1.5891),  # 5
    (39.1129, 95.7448, None),
    (143.399, 3.8457, 1.7433),
    (-262.115, 0.2, None),
    (120.99, 3.3505, 1.62),
    (6334.13, 39.824, None),  # 10
    (INF, 15.0437, None),
    (-30.4404, 1.0, 1.8061),
    (271.044, 3.0862, 1.4875),
    (-32.101, 11.3702, None),
    (476.919, 1.5, 1.8061),  # 15
    (49.3454, 6.552, 1.4875),
    (-51.1172, 0.2, None),
    (106.68, 4.0831, 1.4875),
    (-91.0747, 0.2, None),
    (49.5118, 5.7027, 1.4875),  # 20
    (-120.639, 7.1, None),
    (INF, 38.0, 1.6074),
    (INF, 3.0, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-11")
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
