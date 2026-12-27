"""US9952411B2/embodiment-10: miniature camera lens, 6 elements, 3.69 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.69 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.009, 0.545, (1.544, 55.9)),  # 1
    (3.276, 0.104, None),
    (INF, -0.03, None),  # 3: stop
    (1.397, 0.246, (1.65, 21.4)),
    (1.326, 0.271, None),  # 5
    (15.604, 0.652, (1.544, 55.9)),
    (-2.748, 0.186, None),
    (-1.286, 0.373, (1.64, 23.3)),
    (-2.511, 0.05, None),
    (1.676, 0.27, (1.544, 55.9)),  # 10
    (3.919, 0.523, None),
    (1.857, 0.506, (1.544, 55.9)),
    (1.238, 0.492, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.517, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.94407, 3.0777e-02, 1.8068e-02, 4.1582e-02, -5.2844e-02, 3.6383e-02, 0.0, 0.0),
    2: (2.8512, -4.4676e-01, 1.3437e+00, -2.2546e+00, 2.1341e+00, -8.5359e-01, 0.0, 0.0),
    4: (-0.65533, -6.3042e-01, 1.2369e+00, -1.913e+00, 1.6758e+00, -7.2522e-01, 0.0, 0.0),
    5: (-2.6135, -2.0811e-01, 2.4731e-01, -2.9877e-02, -4.6744e-01, 5.1092e-01, -2.0727e-01, 0.0),
    6: (3.0, -7.4247e-02, 3.9923e-02, -2.1904e-01, 4.0888e-01, -5.2953e-01, 1.8045e-01, 0.0),
    7: (3.0, -1.5479e-01, -4.1921e-02, 1.4306e-01, -1.3351e-01, 3.4684e-02, -5.0428e-03, 0.0),
    8: (-3.5404, -2.0544e-01, -2.6309e-02, 5.8376e-01, -7.68e-01, 4.8358e-01, -1.246e-01, 0.0),
    9: (-0.093943, -2.6928e-01, 3.6489e-01, -2.2565e-01, 1.02e-01, -2.7055e-02, 3.5699e-03, 0.0),
    10: (-9.8789, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-10.0, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-3.913, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952411B2/embodiment-10")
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
