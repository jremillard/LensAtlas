"""US10606035B2/embodiment-9: miniature camera lens, 7 elements, 5.38 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 5.38 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.508, None),  # 1
    (2.637, 0.596, (1.545, 56.1)),
    (5.617, 0.09, None),
    (3.468, 0.3, (1.65, 21.5)),
    (2.083, 0.369, None),  # 5
    (INF, -0.292, None),  # 6: stop
    (3.062, 0.666, (1.544, 56)),
    (24.259, 0.414, None),
    (19.837, 0.35, (1.639, 23.5)),
    (24.794, 0.332, None),  # 10
    (-4.841, 0.841, (1.544, 56)),
    (-4.388, 0.085, None),
    (2.229, 0.533, (1.534, 55.9)),
    (2.928, 1.054, None),
    (6.474, 0.42, (1.534, 55.9)),  # 15
    (1.999, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.45445, 4.1302e-03, -2.7932e-03, 2.7958e-03, -2.2753e-03, 8.306e-04, -1.3085e-04, 0.0, 0.0, 0.0),
    3: (-21.761, 3.2581e-02, -2.8682e-02, 1.4736e-02, -5.2315e-03, 1.2253e-03, -1.6143e-04, 0.0, 0.0, 0.0),
    4: (-26.14, 5.1941e-02, -7.4595e-02, 4.9254e-02, -1.9965e-02, 4.6585e-03, -4.7812e-04, 0.0, 0.0, 0.0),
    5: (-2.4105, -2.696e-02, 1.5222e-02, -3.0722e-02, 2.3762e-02, -7.8795e-03, 9.3533e-04, 0.0, 0.0, 0.0),
    7: (1.8753, -3.0479e-02, 3.0393e-02, -4.8862e-02, 3.5506e-02, -1.1156e-02, 1.3164e-03, 0.0, 0.0, 0.0),
    8: (-90.0, -1.9186e-02, -2.5446e-03, 9.8239e-03, -5.9129e-03, 2.6979e-03, -3.924e-04, 0.0, 0.0, 0.0),
    9: (-76.075, -5.1391e-02, -2.3208e-02, 1.0201e-02, -1.7966e-03, 1.9915e-03, -7.2069e-04, 4.5597e-05, 0.0, 0.0),
    10: (64.983, -1.5669e-02, -3.1011e-02, 1.1306e-02, -4.0888e-04, 8.0736e-05, -3.2303e-05, 7.0949e-06, 0.0, 0.0),
    11: (-79.97, -3.4595e-02, 7.2904e-02, -1.1773e-01, 1.1392e-01, -7.8718e-02, 3.7755e-02, -1.1702e-02, 2.085e-03, -1.6015e-04),
    12: (-76.733, -1.4314e-01, 1.4516e-01, -1.391e-01, 9.9086e-02, -5.0083e-02, 1.703e-02, -3.6714e-03, 4.4987e-04, -2.3624e-05),
    13: (-0.75882, -5.2624e-02, 9.9099e-03, -1.2308e-02, 7.0215e-03, -2.7622e-03, 8.0529e-04, -1.6795e-04, 2.0937e-05, -1.0968e-06),
    14: (-0.5263, 2.1822e-02, -3.2152e-02, 1.0227e-02, -1.6518e-03, 8.6889e-05, 1.5968e-05, -3.1585e-06, 1.9361e-07, -3.2506e-09),
    15: (1.0878, -1.4907e-01, 6.1702e-02, -1.9662e-02, 4.4931e-03, -6.2296e-04, 4.7248e-05, -1.7668e-06, 3.2716e-08, -7.6015e-10),
    16: (-7.303, -7.6094e-02, 3.2174e-02, -1.0963e-02, 2.6426e-03, -4.4229e-04, 4.9607e-05, -3.4892e-06, 1.375e-07, -2.3066e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-9")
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
