"""US10942335B2/embodiment-10: wide-angle lens, 7 elements, 3.78 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.78 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.969, 0.492, (1.545, 56.1)),  # 1
    (3.577, 0.183, None),
    (INF, 0.15, None),  # 3: stop
    (-9.671, 0.531, (1.544, 56)),
    (-1.973, -0.217, None),  # 5
    (INF, 0.261, None),
    (-17.205, 0.204, (1.614, 26)),
    (3.703, 0.257, None),
    (22.55, 0.532, (1.566, 37.4)),
    (6.432, 0.212, None),  # 10
    (-5.782, 1.167, (1.544, 56)),
    (-1.159, 0.02, None),
    (-3.06, 0.4, (1.669, 19.4)),
    (-3.11, 0.181, None),
    (1.361, 0.45, (1.534, 55.9)),  # 15
    (0.696, 1.0, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.018121, 7.1593e-03, 5.154e-02, -1.0809e-01, 1.5541e-01, -1.0792e-01, 3.2753e-02, 0.0, 0.0, 0.0),
    2: (9.1733, -4.8273e-03, -5.8974e-02, 1.7222e-01, -3.2061e-01, 3.0212e-01, -1.1919e-01, 0.0, 0.0, 0.0),
    4: (86.34, -7.6402e-02, 4.1494e-02, -3.5134e-01, 8.1279e-01, -1.1023e+00, 5.3745e-01, 0.0, 0.0, 0.0),
    5: (-0.98585, -3.4899e-02, -4.2778e-02, -3.5087e-01, 8.4414e-01, -8.6063e-01, 3.0194e-01, 0.0, 0.0, 0.0),
    7: (-37.51, -3.4998e-02, -1.0373e-01, 1.1725e-01, -3.62e-01, 5.8185e-01, -4.6792e-01, 1.356e-01, 0.0, 0.0),
    8: (-13.54, -4.6844e-02, 8.3743e-02, -1.4553e-01, 1.3735e-01, -7.4586e-02, 2.204e-02, -2.7698e-03, 0.0, 0.0),
    9: (57.031, -1.122e-01, 6.2155e-02, -9.6307e-02, 1.2634e-01, -7.3594e-02, 1.9877e-02, -2.0737e-03, 0.0, 0.0),
    10: (0.93274, -8.9783e-02, 3.0999e-02, -1.9252e-02, 3.0518e-02, -2.4386e-02, 7.4317e-03, -7.5521e-04, 0.0, 0.0),
    11: (1.6535, -6.082e-02, 1.1117e-02, -1.9438e-02, 1.3029e-01, -1.4882e-01, 7.6275e-02, -2.0469e-02, 2.8123e-03, -1.5645e-04),
    12: (-1.7426, -3.9681e-02, 3.2452e-02, -5.1092e-02, 4.4617e-02, -2.1352e-02, 6.5455e-03, -1.2928e-03, 1.4765e-04, -7.3083e-06),
    13: (-22.02, 1.114e-01, -4.0215e-02, 6.5673e-03, -2.0742e-04, -1.4456e-04, 3.1275e-05, -2.9473e-06, 1.3615e-07, -2.5002e-09),
    14: (-46.088, 1.5376e-01, -7.8052e-02, 2.3238e-02, -4.8108e-03, 6.9739e-04, -6.9395e-05, 4.5282e-06, -1.7459e-07, 3.0071e-09),
    15: (-0.99567, -1.5933e-01, 6.2728e-02, -2.0904e-02, 4.4681e-03, -5.9655e-04, 5.031e-05, -2.6196e-06, 7.6886e-08, -9.6834e-10),
    16: (-2.7564, -5.2641e-02, 1.9507e-02, -5.6158e-03, 1.0354e-03, -1.2072e-04, 8.8466e-06, -3.9074e-07, 9.3488e-09, -9.078e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-10")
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
