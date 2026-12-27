"""US11460678B2/embodiment-14: wide-angle lens, 7 elements, 1.95 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.95 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.887, 0.519, (1.545, 56.1)),  # 1
    (2.078, 0.726, None),
    (2.946, 0.98, (1.639, 23.5)),
    (3.886, 0.236, None),
    (INF, -0.086, None),  # 5: stop
    (1.94, 0.537, (1.545, 55.5)),
    (-5.567, -0.028, None),
    (INF, 0.179, None),
    (4.792, 0.58, (1.544, 56)),
    (-3.296, 0.185, None),  # 10
    (-0.769, 0.365, (1.639, 23.5)),
    (-1.667, 0.03, None),
    (1.686, 0.889, (1.544, 56)),
    (-4.771, 0.082, None),
    (2.477, 0.475, (1.587, 28.3)),  # 15
    (1.299, 0.65, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 8.3335e-02, -4.151e-02, 1.3671e-02, -2.9303e-03, 3.9011e-04, -2.9059e-05, 9.3004e-07, 0.0, 0.0),
    2: (-0.031888, 2.0528e-01, -1.3104e-01, 1.7228e-01, -2.4699e-01, 2.1443e-01, -9.0813e-02, 1.4286e-02, 0.0, 0.0),
    3: (-49.202, 1.7075e-01, -3.2453e-01, 3.7561e-01, -2.5917e-01, 8.5938e-02, -8.1746e-03, -1.1937e-03, 0.0, 0.0),
    4: (-55.141, 1.5052e-02, 2.2447e-01, -1.2688e+00, 4.2842e+00, -6.8748e+00, 4.4734e+00, 0.0, 0.0, 0.0),
    6: (-2.6389, -1.0058e-01, 3.4744e-01, -1.0243e+00, 1.8691e+00, -1.8332e+00, 9.3823e-01, 0.0, 0.0, 0.0),
    7: (-5.6854, -3.6142e-01, 2.066e-01, 1.212e-01, -9.6818e-01, 2.8644e+00, -4.1808e+00, 2.5596e+00, 0.0, 0.0),
    9: (-40.889, -3.6685e-01, 2.9219e-01, -1.8262e+00, 6.3926e+00, -1.0012e+01, 7.2207e+00, -1.8162e+00, 0.0, 0.0),
    10: (-0.0064494, -5.3233e-02, -3.7454e-02, -2.3189e+00, 6.2656e+00, -7.2207e+00, 3.6574e+00, -5.286e-01, 0.0, 0.0),
    11: (-1.2932, 8.9851e-01, -2.9676e+00, 9.4512e+00, -3.0995e+01, 7.3738e+01, -1.0986e+02, 9.5539e+01, -4.39e+01, 8.1789e+00),
    12: (-11.794, -8.1982e-03, 2.3609e-02, -2.5458e-01, 1.2174e+00, -2.1909e+00, 2.0131e+00, -1.0224e+00, 2.7734e-01, -3.186e-02),
    13: (-0.38118, -2.8212e-01, 2.4606e-01, -1.9126e-01, 1.216e-01, -6.2903e-02, 2.2833e-02, -5.159e-03, 6.4777e-04, -3.6087e-05),
    14: (-37.584, 1.1064e-01, -4.4657e-01, 6.7989e-01, -5.4758e-01, 2.6751e-01, -8.2962e-02, 1.606e-02, -1.7788e-03, 8.6417e-05),
    15: (-0.047372, -1.6483e-01, -2.7708e-01, 5.4083e-01, -4.3393e-01, 1.9942e-01, -5.5795e-02, 9.2942e-03, -8.3424e-04, 3.0327e-05),
    16: (-0.86854, -3.3483e-01, 2.1305e-01, -1.0166e-01, 3.3753e-02, -7.8864e-03, 1.2827e-03, -1.3885e-04, 8.9973e-06, -2.6378e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-14")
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
