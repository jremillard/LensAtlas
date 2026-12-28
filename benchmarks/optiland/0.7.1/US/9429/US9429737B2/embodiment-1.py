"""US9429737B2/embodiment-1: miniature camera lens, 6 elements, 3.66 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.183, None),  # 1: stop
    (1.806, 0.364, (1.544, 55.9)),
    (2.036, 0.1, None),
    (1.28, 0.316, (1.544, 55.9)),
    (1.664, 0.188, None),  # 5
    (10.24, 0.492, (1.544, 55.9)),
    (-2.248, 0.224, None),
    (-0.919, 0.485, (1.64, 23.3)),
    (-2.345, 0.035, None),
    (1.323, 0.3, (1.535, 56.3)),  # 10
    (3.511, 0.706, None),
    (2.718, 0.44, (1.535, 56.3)),
    (1.386, 0.492, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.267, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1741, -1.1914e-02, 1.0882e-01, -1.8078e-01, 1.7895e-01, -9.8335e-02, 0.0, 0.0),
    3: (-19.136, -1.8076e-01, 3.6402e-01, -5.6911e-01, 4.7408e-01, -2.3496e-01, 0.0, 0.0),
    4: (-6.3851, -2.1616e-01, 5.0209e-02, -4.1204e-02, -8.6457e-02, -4.5442e-02, 0.0, 0.0),
    5: (-2.8793, -1.9319e-01, -1.8064e-01, 1.5874e-01, -5.8e-02, -2.516e-01, 2.0208e-01, 0.0),
    6: (-11.741, -1.038e-01, -1.6975e-01, 8.2887e-02, -1.9927e-01, 2.6764e-01, -5.5201e-02, 0.0),
    7: (-20.0, -2.6263e-01, -7.315e-02, 4.7717e-02, 1.501e-01, -1.1984e-01, 6.477e-02, 0.0),
    8: (-4.9652, -2.7395e-01, -1.8043e-01, 6.7082e-01, -6.5428e-01, 3.8321e-01, -9.0945e-02, 0.0),
    9: (0.038701, -1.11e-01, 2.7731e-02, 1.6794e-01, -2.0155e-01, 1.0609e-01, -1.8429e-02, 0.0),
    10: (-7.5636, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (1.1041, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-20.0, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-4.7394, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9429737B2/embodiment-1")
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
