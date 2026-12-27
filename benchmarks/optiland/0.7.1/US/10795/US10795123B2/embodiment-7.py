"""US10795123B2/embodiment-7: wide-angle lens, 6 elements, 0.9 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.9 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.058, 1.314, (1.697, 55.5)),  # 1
    (5.014, 1.697, None),
    (122.533, 2.3, (1.544, 55.9)),
    (2.675, 2.903, None),
    (-30.093, 3.5, (1.639, 23.5)),  # 5
    (-4.936, 1.417, None),
    (INF, 0.096, None),  # 7: stop
    (4.009, 3.116, (1.544, 55.9)),
    (-0.638, 0.03, (1.485, 53.2)),
    (-0.632, 0.721, (1.639, 23.5)),  # 10
    (-1.542, 1.006, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.722, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (95.0, 3.0251e-02, -5.1484e-03, 7.5624e-04, -7.4074e-05, 4.5088e-06, -1.5814e-07, 2.3991e-09),
    4: (-0.67187, 2.7259e-02, -2.285e-03, -3.7441e-04, 4.0406e-05, -8.2585e-07, 0.0, 0.0),
    5: (90.572, -2.8772e-03, 4.6693e-04, -3.4262e-05, 4.1041e-06, 0.0, 0.0, 0.0),
    6: (-3.9119, 1.9575e-03, -3.2521e-05, 1.0155e-04, -8.9056e-06, 0.0, 0.0, 0.0),
    8: (-1.4776, 1.2825e-02, -4.3925e-03, 5.1428e-03, -1.9056e-03, 0.0, 0.0, 0.0),
    9: (-0.81925, -1.6137e-01, 5.0348e-01, -2.338e-01, -1.1178e-02, 2.5476e-02, 0.0, 0.0),
    10: (-0.86276, 1.1662e-02, 1.3034e-01, -3.3085e-02, -1.7839e-02, 9.3746e-03, 0.0, 0.0),
    11: (-2.9676, -1.1507e-02, 5.9592e-03, -9.9863e-05, -2.6353e-05, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795123B2/embodiment-7")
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
