"""US10222591B1/embodiment-1: miniature camera lens, 7 elements, 3.891 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.891 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.326, 0.22, (1.6713, 19.24)),
    (1.759, 0.055, None),
    (2.224, 0.511, (1.854, 40.38)),
    (15.394, 0.078, None),  # 5
    (-10.565, 0.289, (1.8014, 45.45)),
    (-5.075, 0.963, None),
    (16.171, 0.294, (1.6613, 20.37)),
    (4.506, 0.202, None),
    (-6.42, 0.873, (1.5352, 56.12)),  # 10
    (-0.966, 0.03, None),
    (48.829, 0.25, (1.5352, 56.12)),
    (4.203, 0.03, None),
    (2.873, 0.408, (1.5352, 56.12)),
    (0.951, 0.636, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-25.446, -5.4425e-02, 2.6966e-02, -1.3874e-02, -2.1339e-02, 3.0108e-02, -4.0139e-03, -6.629e-03),
    3: (-8.9066, -4.1645e-02, 4.975e-03, 2.3733e-02, 1.2479e-02, -1.1762e-02, -1.5902e-02, 7.5404e-03),
    4: (-1.353, -6.036e-02, 2.7643e-02, 1.0199e-02, -4.7289e-03, -4.2422e-03, -8.1042e-05, -6.511e-04),
    5: (0.0, -3.1952e-02, -2.1917e-02, -1.4453e-02, 1.3093e-02, 4.013e-03, -1.4527e-03, 0.0),
    6: (0.0, -1.2624e-02, -8.6103e-03, 4.331e-04, -2.074e-04, 4.3141e-03, 0.0, 0.0),
    7: (-2.221, -2.7683e-03, 1.1724e-02, 5.0181e-03, -1.5485e-03, -3.5741e-03, 0.0, 0.0),
    8: (0.0, -1.5159e-01, 4.0322e-02, -2.5821e-02, 7.5139e-03, 1.3638e-03, 1.0165e-03, -1.5411e-03),
    9: (-61.203, -8.3976e-02, 8.3952e-03, 3.0421e-03, -4.1791e-04, 5.3992e-04, -1.4059e-04, -1.9363e-05),
    10: (8.9392, -2.1589e-02, 2.6903e-02, -5.0363e-03, 9.2202e-04, 2.3705e-05, -3.9816e-05, 4.515e-06),
    11: (-3.8442, -6.883e-02, 2.9496e-02, -1.0826e-03, -2.565e-04, 6.2386e-06, 2.7216e-06, 5.7509e-06),
    12: (64.61, -2.3386e-02, 1.5162e-03, 3.3365e-04, -2.5432e-05, -1.8345e-05, -8.8993e-07, 0.0),
    13: (-7.1061, -1.9525e-03, -1.7699e-04, -5.1669e-05, 8.5913e-06, 4.5752e-07, -1.1649e-07, -2.6476e-08),
    14: (-6.2585, -1.068e-02, -3.3533e-05, 1.4246e-04, 4.5406e-06, -7.0287e-07, -2.5306e-07, 0.0),
    15: (-5.2821, -2.2271e-02, 2.989e-03, -2.7544e-04, 3.2405e-06, 6.1804e-07, -4.8863e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222591B1/embodiment-1")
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
