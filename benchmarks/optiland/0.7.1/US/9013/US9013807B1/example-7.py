"""Miniature camera lens, 6 elements, 3.95 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.3877, -0.027591, -0.021332, -0.0071007, -0.012589, 0.019307, -0.010583),
    2: (-19.72, -0.021825, -0.036086, 0.018236, -0.018073, 0.0036629, 0.0028955),
    4: (3.0, 0.064036, -0.019739, 0.019567, -0.018592, 0.01463, -0.0049496),
    5: (-33.621, 0.022044, 0.006949, 0.011037, -0.022037, 0.022933, -0.0075622),
    6: (3.0, -0.11348, -0.0025715, 0.010616, -0.015673, 0.0081293, 0.0),
    7: (-9.2587, -0.085952, -0.022623, 0.010494, -0.0046839, 0.00051014, 0.0),
    8: (1.858, -0.0056673, -0.006309, -0.023922, 0.015919, -0.0035892, 0.0003438),
    9: (-2.8867, -0.020595, -0.0098838, 2.0454e-05, 0.00029552, 0.00036448, 0.0),
    10: (-20.0, 0.0063958, -0.0079142, -0.00019175, 5.0211e-06, 2.1726e-06, 0.0),
    11: (-20.0, -0.03909, 0.021082, -0.011153, 0.0031287, -0.00044755, 2.6015e-05),
    12: (-1.0, -0.10741, 0.012863, 0.0012688, -0.00029055, -1.2517e-05, 3.1634e-06),
    13: (-3.9904, -0.049734, 0.010902, -0.0015554, 9.2486e-05, 2.078e-06, -3.9678e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.949, 0.563, 1.544),  # 1
    (-2.581, -0.107, None),
    (INF, 0.177, None),
    (-20.515, 0.265, 1.634),
    (3.19, 0.578, None),  # 5
    (7.25, 0.448, 1.544),
    (29.11, 0.599, None),
    (-4.452, 0.784, 1.535),
    (-1.034, 0.12, None),
    (-7.756, 0.28, 1.64),  # 10
    (9.677, 0.104, None),
    (2.7, 0.478, 1.544),
    (1.011, 0.75, None),
    (INF, 0.21, 1.517),
    (INF, 0.315, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9013807B1/example-7")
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
