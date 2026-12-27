"""US11106011B2/embodiment-6: miniature camera lens, 7 elements, 5.58 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.58 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.922, 0.98, (1.545, 56)),  # 1
    (11.449, 0.125, None),
    (-11.473, 0.269, (1.66, 20.4)),
    (-25.41, 0.389, None),
    (INF, -0.257, None),  # 5: stop
    (13.917, 0.474, (1.535, 56.3)),
    (-10.434, 0.075, None),
    (33.477, 0.496, (1.669, 19.4)),
    (3.875, 0.49, None),
    (8.11, 0.269, (1.65, 21.5)),  # 10
    (15.731, 0.284, None),
    (-5.607, 0.542, (1.559, 40.4)),
    (2.946, 0.05, None),
    (2.494, 0.73, (1.66, 20.4)),
    (5.287, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.659, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1644, 1.3997e-02, 9.1327e-04, 5.7735e-04, -2.4117e-04, -5.1428e-05, 0.0, 0.0),
    2: (-14.19, 7.7025e-02, -5.618e-02, 1.9924e-02, -3.5089e-03, 2.0688e-04, 0.0, 0.0),
    3: (-6.2685, 2.4738e-01, -2.0274e-01, 9.5977e-02, -2.2216e-02, 2.0711e-03, 0.0, 0.0),
    4: (5.3195, 3.1288e-01, -1.9493e-01, 1.2311e-02, 4.7786e-02, -1.5039e-02, 0.0, 0.0),
    6: (-90.0, 1.6856e-01, -4.4196e-02, -8.3438e-02, 7.5623e-02, -1.4962e-02, -1.129e-03, 0.0),
    7: (-90.0, 5.8463e-02, 2.9579e-03, -5.5966e-02, 4.1198e-02, -9.2148e-03, 0.0, 0.0),
    8: (90.0, 6.9751e-03, -6.9114e-03, -4.4441e-03, -1.1247e-03, 1.3786e-03, 0.0, 0.0),
    9: (-27.299, -4.978e-03, -2.7929e-03, -6.3363e-03, -1.4249e-03, -3.7576e-05, 0.0, 0.0),
    10: (4.8201, -1.7446e-01, 1.2764e-01, -2.756e-01, 2.227e-01, -2.0121e-02, -9.4253e-02, 4.0442e-02),
    11: (88.459, -1.7104e-01, 1.0774e-01, -2.7204e-01, 3.9865e-01, -3.0043e-01, 1.101e-01, -1.4978e-02),
    12: (14.137, -5.9357e-02, -3.6053e-02, -2.9399e-02, 1.207e-01, -8.5316e-02, 1.8429e-02, 0.0),
    13: (-90.0, -1.1486e-01, 6.9733e-02, -2.7229e-02, 2.4416e-03, 8.2074e-04, -1.5222e-04, 0.0),
    14: (-49.67, -1.4022e-01, 6.1976e-02, 7.021e-03, -2.8956e-02, 1.5123e-02, -3.261e-03, 2.581e-04),
    15: (4.4507, -1.2411e-01, 5.5261e-02, -2.2568e-02, 6.1142e-03, -1.0618e-03, 1.1718e-04, -6.8879e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106011B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
