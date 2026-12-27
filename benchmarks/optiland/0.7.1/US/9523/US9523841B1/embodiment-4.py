"""US9523841B1/embodiment-4: miniature camera lens, 8 elements, 7.74 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.74 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.394, None),  # 1: stop
    (3.592, 0.478, (1.535, 55.7)),
    (5.412, 0.269, None),
    (5.309, 0.719, (1.544, 56)),
    (183.235, 0.05, None),  # 5
    (9.205, 0.35, (1.66, 20.4)),
    (4.704, 0.951, None),
    (-9.981, 0.372, (1.584, 28.2)),
    (-11.569, 0.245, None),
    (31.598, 0.464, (1.544, 56)),  # 10
    (-17.226, 0.138, None),
    (-5.67, 0.633, (1.544, 56)),
    (88.329, 0.092, None),
    (2.648, 1.122, (1.544, 56)),
    (7.321, 1.84, None),  # 15
    (-99.548, 0.934, (1.544, 56)),
    (4.163, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6591, 4.0566e-03, 1.4272e-04, -1.0427e-03, 6.3231e-04, -2.3511e-04, 4.3392e-05, -2.8704e-06),
    3: (-20.197, 1.0732e-03, -5.83e-03, 3.2053e-03, -1.3623e-03, 3.911e-04, -6.2408e-05, 4.4465e-06),
    4: (-5.0324, -8.2331e-03, -9.631e-04, 4.0402e-04, -4.1634e-05, 2.0869e-05, -5.7071e-06, 0.0),
    5: (-1.0, -1.6405e-02, 7.3921e-03, -2.9594e-03, 6.154e-04, -7.87e-05, 3.2919e-06, 0.0),
    6: (-5.6195, -2.0112e-02, 1.0189e-02, -3.1824e-03, 5.5217e-04, -5.5034e-05, 3.2207e-06, 0.0),
    7: (-21.734, 1.5639e-02, -6.0842e-03, 2.7588e-03, -7.7156e-04, 1.2664e-04, -8.3124e-06, 0.0),
    8: (-14.795, -1.8837e-03, -1.5886e-03, 1.18e-04, -3.4619e-05, 1.5165e-05, -6.9091e-07, 0.0),
    9: (-74.79, -3.2467e-03, -9.326e-04, -8.4165e-05, -6.936e-07, 2.3815e-06, 0.0, 0.0),
    10: (-1.0, -1.1473e-02, 2.4901e-04, -9.2783e-05, 3.5601e-06, -2.9812e-06, 0.0, 0.0),
    11: (37.178, -4.163e-02, 1.5088e-02, -4.488e-03, 8.1477e-04, -6.6283e-05, 6.4566e-07, 1.4828e-07),
    12: (0.007423, -2.9429e-03, 5.4203e-03, -2.7037e-03, 5.8579e-04, -5.7307e-05, 2.1185e-06, 0.0),
    13: (-90.0, -1.1561e-02, -6.935e-04, 1.3772e-04, -2.9013e-05, 3.0804e-06, -1.1551e-07, 0.0),
    14: (-3.5569, -7.5544e-03, 8.6719e-04, -3.9812e-04, 4.6305e-05, -2.6926e-06, 7.1494e-08, 0.0),
    15: (1.2666, 1.2691e-02, -3.8733e-03, 4.2689e-04, -2.6275e-05, 9.2849e-07, -1.729e-08, 1.2274e-10),
    16: (-14.986, -2.2298e-02, 9.9415e-04, 2.0078e-04, -2.6032e-05, 1.3178e-06, -3.2161e-08, 3.1334e-10),
    17: (-0.81535, -2.2702e-02, 2.2032e-03, -1.68e-04, 8.5055e-06, -2.7972e-07, 5.6947e-09, -5.5153e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9523841B1/embodiment-4")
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
