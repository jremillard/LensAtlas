"""US12436366B2/embodiment-5: camera lens, 5 elements, 15.79 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 15.79 / 3.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.74, None),  # 1
    (4.0944, 1.749, (1.544, 56)),
    (88.6394, 0.04, None),
    (16.0217, 0.82, (1.639, 23.5)),
    (4.2708, 0.394, None),  # 5
    (INF, -0.114, None),  # 6: stop
    (9.9458, 0.63, (1.566, 37.4)),
    (17.6958, 2.011, None),
    (-5.5824, 0.508, (1.686, 18.4)),
    (-4.7211, -0.329, None),  # 10
    (INF, 0.379, None),
    (3.7709, 0.613, (1.566, 37.4)),
    (2.7994, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 6.941, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0755036, -7.1405351e-04, -7.0575421e-05, -7.6429104e-06, 4.6412237e-07, 0.0, 0.0, 0.0),
    3: (-54.6865, 4.166881e-03, -1.9020717e-03, 5.6320719e-04, -6.8563852e-05, 3.0886233e-06, 0.0, 0.0),
    4: (36.9458, -5.6208287e-05, -1.682797e-03, 5.2853537e-04, -6.4150979e-05, 5.322894e-07, 1.6261472e-07, 0.0),
    5: (2.21267, -3.1968292e-03, -2.4107089e-03, 5.8990793e-04, -1.980278e-05, 6.3433262e-06, -4.2177034e-06, 0.0),
    7: (20.8759, 5.2825209e-03, -4.9915774e-03, 1.8191014e-03, -2.8127121e-04, 5.3570278e-05, -8.4396892e-06, 0.0),
    8: (-90.0, 4.4697913e-03, -3.9413008e-03, 1.5484682e-03, -2.873351e-04, 3.1787092e-05, -1.122915e-06, 0.0),
    9: (1.05878, 4.5976976e-02, -3.6297813e-02, 1.8199858e-02, -7.0023354e-03, 1.6779093e-03, -2.2476721e-04, 1.2237074e-05),
    10: (-2.21504, 2.9411023e-02, -2.9247475e-02, 1.6421771e-02, -6.5377084e-03, 1.5562851e-03, -2.0003449e-04, 1.0506743e-05),
    12: (-12.2355, -4.7887549e-02, 2.6896522e-03, 5.3948464e-03, -3.158252e-03, 8.1637201e-04, -1.0148601e-04, 4.7338119e-06),
    13: (-10.738, -2.6060979e-02, 1.6367332e-03, 1.8552485e-03, -1.0059486e-03, 2.4424429e-04, -2.9873899e-05, 1.4725256e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436366B2/embodiment-5")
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
