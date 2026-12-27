"""US9429737B2/embodiment-5: miniature camera lens, 6 elements, 3.72 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.72 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.216, None),  # 1: stop
    (1.713, 0.399, (1.544, 55.9)),
    (2.883, 0.159, None),
    (1.873, 0.315, (1.544, 55.9)),
    (2.228, 0.285, None),  # 5
    (-650.737, 0.442, (1.544, 55.9)),
    (-3.164, 0.189, None),
    (-0.884, 0.25, (1.64, 23.3)),
    (-1.632, 0.06, None),
    (1.324, 0.257, (1.544, 55.9)),  # 10
    (3.163, 0.684, None),
    (2.218, 0.441, (1.544, 55.9)),
    (1.316, 0.492, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.396, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.80127, 1.6215e-04, 2.4657e-02, -5.9368e-02, 6.8896e-02, -5.1579e-02, 0.0, 0.0),
    3: (-18.942, -3.5149e-02, -1.729e-02, 2.4805e-02, -6.0852e-02, 1.0929e-02, 0.0, 0.0),
    4: (-3.7087, -1.2811e-01, -6.203e-04, -9.2327e-03, -2.184e-03, -2.3253e-02, 0.0, 0.0),
    5: (-3.624, -8.3352e-02, -1.0709e-01, 6.9476e-02, -7.552e-02, -2.9837e-02, 2.8753e-02, 0.0),
    6: (-50.0, -7.7997e-02, -1.2557e-01, 5.5161e-02, -8.4086e-02, -1.2756e-02, 4.7667e-02, 0.0),
    7: (-15.819, -1.105e-01, -6.863e-02, -8.544e-02, 1.0959e-01, -4.4328e-02, 1.5147e-02, 0.0),
    8: (-3.61, -3.9188e-02, -3.6457e-01, 6.8104e-01, -6.2465e-01, 3.0367e-01, -5.6361e-02, 0.0),
    9: (-1.0349, -4.5563e-02, -7.7785e-02, 2.8647e-01, -2.5086e-01, 9.674e-02, -7.9207e-03, 0.0),
    10: (-7.4356, 7.8825e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (-0.21293, 1.7556e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-16.318, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-4.6552, -1.8221e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-5")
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
