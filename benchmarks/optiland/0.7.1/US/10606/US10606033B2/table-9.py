"""US10606033B2/table-9: miniature camera lens, 7 elements, 3.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.9458289, 6.763, (1.497, 81.61)),  # 1
    (10.8405598, 6.93, None),
    (-66.97315291, 4.236, (1.497, 81.61)),
    (5.919261013, 8.213, None),
    (20.24799947, 5.315, (1.565, 54.5)),  # 5
    (-6.960408704, -1.233, None),
    (INF, 2.239, None),  # 7: stop
    (12.13055189, 3.99, (1.565, 58)),
    (-12.94165934, 0.104, None),
    (-35.63020232, 1.161, (1.661, 20.4)),  # 10
    (4.699316236, 0.67, None),
    (5.545669865, 3.709, (1.565, 58)),
    (-28.21381415, 1.25, None),
    (9.280768369, 1.524, (1.661, 20.4)),
    (7.814031928, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.22, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-16.2151, -1.852939e-04, -2.358871e-06, -7.757225e-09, 8.671595e-09),
    6: (-0.3205843, 5.921411e-04, -1.079554e-06, -2.125122e-07, 1.070195e-08),
    8: (-3.949323, 2.986636e-04, 2.117306e-05, -3.0154e-07, 7.441789e-09),
    9: (3.405073, 5.091138e-04, -2.656989e-05, 3.838327e-07, 1.106316e-08),
    10: (43.84252, 3.717279e-06, -7.027377e-05, 2.30834e-07, 4.774476e-08),
    11: (-3.791675, 9.868087e-04, -4.854722e-05, -2.115132e-06, 8.591432e-08),
    12: (-4.569282, 1.28773e-03, 4.963414e-05, -2.274142e-06, 6.341487e-08),
    13: (27.54744, -7.359233e-04, 1.664292e-04, -2.439957e-06, 2.079774e-07),
    14: (2.200788, -5.075236e-03, -6.448258e-05, 8.434158e-06, -5.327453e-07),
    15: (-5.88109, -2.194556e-03, -9.316784e-05, 5.831964e-07, 5.216406e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606033B2/table-9")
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
