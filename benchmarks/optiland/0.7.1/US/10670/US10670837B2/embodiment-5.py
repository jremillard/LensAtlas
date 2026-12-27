"""US10670837B2/embodiment-5: miniature camera lens, 7 elements, 3.79 mm, f/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 1.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.428, None),  # 1: stop
    (2.012, 0.559, (1.545, 56)),
    (5.903, 0.092, None),
    (3.092, 0.2, (1.669, 19.5)),
    (2.153, 0.114, None),  # 5
    (4.389, 0.348, (1.544, 56)),
    (8.756, 0.279, None),
    (17.034, 0.365, (1.582, 30.2)),
    (208.333, 0.345, None),
    (-33.412, 0.659, (1.544, 56)),  # 10
    (-3.035, 0.02, None),
    (-60.149, 0.361, (1.65, 21.8)),
    (131.932, 0.412, None),
    (1.954, 0.647, (1.511, 56.8)),
    (0.996, 0.5, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.56472, -4.8312e-03, -8.9066e-03, 2.4722e-02, -3.5333e-02, 2.2075e-02, -5.21e-03, 0.0),
    3: (-1.0, -5.1264e-02, 9.4654e-02, -1.1897e-01, 7.8883e-02, -2.0606e-02, -2.4066e-04, 0.0),
    4: (-2.0708, -1.3156e-01, 1.8971e-01, -2.454e-01, 1.8609e-01, -6.5991e-02, 6.2051e-03, 0.0),
    5: (-4.2419, -5.8711e-02, 1.3958e-01, -1.7467e-01, 1.0938e-01, -2.4909e-02, -2.9411e-03, 0.0),
    6: (-16.794, -2.8566e-04, 3.3917e-02, -3.2367e-02, -9.2926e-03, 1.4071e-02, -2.6882e-03, 0.0),
    7: (-89.572, -5.9749e-03, -3.6078e-03, -1.305e-03, -2.5493e-03, -5.1129e-03, 2.2315e-03, 0.0),
    8: (-89.997, -7.1001e-02, 2.3049e-02, -5.8141e-02, -2.5785e-02, 1.0089e-01, -8.7023e-02, 2.3293e-02),
    9: (1.0, -9.6551e-02, 8.9896e-02, -1.2175e-01, 4.2544e-02, 2.5822e-02, -2.8847e-02, 7.9978e-03),
    10: (-28.873, -1.7924e-01, 1.8049e-01, -1.0717e-01, 4.8041e-03, 1.6243e-02, -3.8149e-03, 0.0),
    11: (1.3018, -2.0679e-01, 3.3083e-01, -3.3228e-01, 2.0436e-01, -7.7584e-02, 1.6891e-02, -1.5817e-03),
    12: (-90.0, 1.6766e-01, -1.0099e-01, 1.4354e-03, 1.3576e-02, -4.3698e-03, 4.2437e-04, 0.0),
    13: (1.8346, 2.5183e-01, -2.019e-01, 7.9598e-02, -1.8715e-02, 2.6065e-03, -1.9773e-04, 6.289e-06),
    14: (-23.078, -9.4609e-02, 1.9454e-02, -5.7842e-04, -2.6111e-04, 3.7398e-05, -2.0357e-06, 4.0654e-08),
    15: (-5.3018, -5.5186e-02, 1.9001e-02, -5.151e-03, 7.4476e-04, -5.7074e-05, 2.2836e-06, -3.8943e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670837B2/embodiment-5")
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
