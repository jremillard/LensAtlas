"""US12800881B2/embodiment-7: wide-angle lens, 6 elements, 3.39 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.5598, 0.894, (1.536, 56.1)),  # 1
    (17.502, 1.571, None),
    (INF, 0.085, None),  # 3: stop
    (84.0011, 1.504, (1.535, 56)),
    (-2.8127, 0.085, None),  # 5
    (-4.0097, 0.558, (1.616, 23.5)),
    (21.391, 0.337, None),
    (7.9475, 2.452, (1.535, 56)),
    (6.2684, 0.101, None),
    (3.7287, 2.5, (1.535, 56)),  # 10
    (-2.7037, -1.538, None),
    (INF, 1.588, None),
    (3.8011, 1.44, (1.616, 23.5)),
    (1.9146, 2.5, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.739724, 4.52688e-02, -9.87283e-03, 2.00174e-03, -2.91274e-04, 2.77401e-05, -1.53001e-06, 3.72626e-08),
    2: (-90.0, 5.65592e-02, -5.13497e-03, -5.71009e-04, 1.02903e-03, -2.33749e-04, 1.62339e-05, 0.0),
    4: (3.22792, 6.10188e-03, -1.88269e-03, 7.09299e-04, -5.97071e-04, 0.0, 0.0, 0.0),
    5: (-2.43614, -3.25564e-02, 1.68283e-02, -9.33989e-03, 1.85584e-03, -1.4166e-04, 0.0, 0.0),
    6: (-8.72299, -6.01902e-02, 3.03923e-02, -1.26951e-02, 2.08694e-03, -6.12824e-05, 0.0, 0.0),
    7: (83.0835, -2.99222e-02, 1.60233e-02, -4.84101e-03, 7.59765e-04, -4.85518e-05, 0.0, 0.0),
    8: (2.68745, -1.5461e-02, 4.87544e-03, -9.36635e-04, 8.7081e-05, -3.12714e-06, 0.0, 0.0),
    9: (2.35261, -9.3251e-02, 2.72553e-02, -5.65148e-03, 8.11773e-04, -7.6643e-05, 4.15531e-06, -9.68944e-08),
    10: (-1.08763, -7.95035e-02, 2.29228e-02, -4.2366e-03, 5.26008e-04, -4.25396e-05, 1.98999e-06, -4.02274e-08),
    11: (-0.513108, 1.85629e-02, -2.67431e-03, 4.04299e-04, -4.29334e-05, 3.23395e-06, -1.53354e-07, 3.56111e-09),
    13: (-0.78476, -9.23438e-03, 2.17019e-03, -5.69148e-04, 8.93273e-05, -8.78839e-06, 4.80803e-07, -1.08534e-08),
    14: (-3.85329, 2.98155e-03, 1.92664e-04, -1.4556e-04, 3.06268e-05, -4.15032e-06, 2.97944e-07, -8.37623e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-7")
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
