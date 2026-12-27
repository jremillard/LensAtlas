"""US12687702B2/table-1: miniature camera lens, 7 elements, 2.869 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.869 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -12.445, None),  # 1: stop
    (18.716, 1.1, (1.7725, 49.61)),
    (4.69, 2.255, None),
    (38.532, 0.916, (1.5365, 55.98)),
    (4.503, 2.185, None),  # 5
    (-21.592, 5.018, (1.6604, 20.53)),
    (-7.728, 1.241, None),
    (13.793, 2.576, (1.497, 81.59)),
    (-5.578, 0.1, None),
    (25.492, 2.328, (1.5365, 55.98)),  # 10
    (-18.929, 0.0, None),
    (-18.929, 0.879, (1.6604, 20.53)),
    (4.273, 0.627, None),
    (4.034, 3.831, (1.5365, 55.98)),
    (-11.793, 0.512, None),  # 15
    (INF, 0.9, (1.5168, 64.21)),
    (INF, 2.984, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (71.081, 5.5394e-03, -7.7793e-04, 1.1371e-04, -1.266e-05, 9.787e-07, -5.0332e-08, 1.6449e-09, -3.1121e-11, 2.6723e-13),
    5: (0.43014, 6.1227e-03, 1.8796e-04, -6.7359e-04, 3.3172e-04, -8.7403e-05, 1.3821e-05, -1.3134e-06, 6.923e-08, -1.5602e-09),
    6: (33.832, -1.7573e-03, -5.6818e-04, 2.8022e-04, -9.3201e-05, 1.8451e-05, -2.2261e-06, 1.5581e-07, -5.4786e-09, 6.5689e-11),
    7: (-14.122, -4.7562e-03, 3.2965e-04, 3.0664e-05, -3.4858e-05, 1.2544e-05, -2.5449e-06, 3.0139e-07, -1.931e-08, 5.1572e-10),
    10: (-283.19, -1.8656e-03, 2.9801e-04, -4.069e-04, 2.1786e-04, -6.7539e-05, 1.2812e-05, -1.4639e-06, 9.2461e-08, -2.4765e-09),
    11: (12.576, -1.6444e-02, 4.29e-03, -4.6376e-04, -1.9828e-04, 9.0109e-05, -1.7219e-05, 1.8131e-06, -1.0205e-07, 2.382e-09),
    12: (12.576, -1.6444e-02, 4.29e-03, -4.6376e-04, -1.9828e-04, 9.0109e-05, -1.7219e-05, 1.8131e-06, -1.0205e-07, 2.382e-09),
    13: (-6.7118, -5.7913e-03, 2.1312e-03, -5.8803e-04, 1.0598e-04, -1.3018e-05, 1.0669e-06, -5.5242e-08, 1.6154e-09, -2.0126e-11),
    14: (-3.3635, -4.3202e-03, 1.2797e-03, -2.3808e-04, 3.3336e-05, -3.4403e-06, 2.4804e-07, -1.1729e-08, 3.2457e-10, -3.9755e-12),
    15: (-106.92, -6.6855e-03, 1.6352e-03, -3.0086e-04, 4.2204e-05, -4.1115e-06, 2.6788e-07, -1.1186e-08, 2.7032e-10, -2.8668e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687702B2/table-1")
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
