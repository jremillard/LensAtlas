"""US9835828B2/embodiment-5: miniature camera lens, 5 elements, 2.872 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.872 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (245.986, 8.0, (1.617998, 63.3959)),  # 1
    (6.51036, 10.50164, None),
    (-16.4871, 3.704855, (1.632, 23.4)),
    (39.92855, 0.096415, None),
    (INF, 0.103798, None),  # 5: stop
    (10.43694, 1.892628, (1.565, 58)),
    (-5.99334, 0.05, None),
    (3.92411, 3.000401, (1.565, 58)),
    (-5.70359, 0.135004, None),
    (-6.12175, 0.629304, (1.65, 21.4)),  # 10
    (4.84381, 0.7, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 2.1628, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (32.605077, -2.92608e-03, -1.17831e-05, 5.31561e-05, -8.44462e-06, 7.43485e-07, -5.21505e-12),
    4: (24.689602, -1.43322e-03, 2.7907e-04, 2.13513e-05, -2.9462e-06, -6.32108e-08, 1.64885e-08),
    6: (-17.845907, 3.24855e-03, -2.71009e-04, 2.78412e-05, -5.57617e-06, 1.2499e-11, -2.6671e-16),
    7: (-2.217866, -1.42451e-03, 1.79245e-05, -2.83657e-05, -4.03031e-07, 2.86041e-07, -4.12385e-08),
    8: (-0.503414, -1.03737e-03, 1.73682e-04, 3.99807e-06, -2.43309e-06, 2.64171e-07, 7.22658e-09),
    9: (-2.42648, -2.7225e-03, 1.69583e-03, -5.85812e-05, -7.80553e-05, 1.30969e-05, -5.48989e-07),
    10: (4.117109, 2.70682e-03, 6.32228e-04, -2.01844e-04, 1.28782e-05, -2.46793e-06, 5.79422e-07),
    11: (3.027811, 6.81434e-03, -1.83641e-03, 8.21925e-05, -2.25961e-05, 6.02923e-06, -1.11235e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9835828B2/embodiment-5")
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
