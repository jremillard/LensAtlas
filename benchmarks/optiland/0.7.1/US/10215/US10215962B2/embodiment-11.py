"""US10215962B2/embodiment-11: wide-angle lens, 6 elements, 1.52 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.52 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.849, 1.6, (1.717, 48)),  # 1
    (1.305, 1.207, None),
    (-3.269, 0.987, (1.741, 27.8)),
    (-1.831, 0.134, None),
    (-2.519, 1.465, (1.697, 48.5)),  # 5
    (-2.081, -0.123, None),
    (INF, 0.586, None),  # 7: stop
    (4.848, 1.422, (1.518, 59)),
    (-1.636, 0.035, None),
    (-1.229, 0.58, (1.741, 27.8)),  # 10
    (188.286, 0.085, None),
    (2.594, 2.372, (1.487, 70.4)),
    (-1.835, 0.774, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.923, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (4.4732, 2.6187e-02, -2.2848e-02, 3.1319e-02, -2.3627e-02, 1.1951e-02, -2.3561e-03, 0.0),
    4: (-6.225, 7.5413e-02, -1.3858e-01, 2.51e-01, -2.2611e-01, 1.1733e-01, -1.6108e-02, 0.0),
    5: (-31.408, -3.9462e-03, 9.9699e-02, -9.325e-02, 8.3504e-02, -2.295e-02, 0.0, 0.0),
    6: (-10.893, -1.2912e-01, 1.3101e-01, -1.2304e-01, 7.3984e-02, -1.2634e-02, 0.0, 0.0),
    8: (-90.0, 8.6487e-02, -1.4735e-01, 1.5569e-01, -1.0679e-01, 2.9561e-02, 0.0, 0.0),
    9: (-0.26965, -3.8304e-01, 7.4371e-01, -6.9795e-01, 3.4613e-01, -8.9659e-02, 1.0127e-02, 0.0),
    10: (-1.3412, -1.0819e-01, 3.1007e-01, -2.8352e-01, 1.0135e-01, -8.7764e-03, -1.1213e-03, 0.0),
    11: (-90.0, 1.2539e-01, -1.1272e-01, 7.4402e-02, -3.3581e-02, 9.3933e-03, -1.4594e-03, 9.5902e-05),
    12: (-8.9533, 7.5928e-03, -1.9681e-03, 2.5307e-03, -1.1616e-03, 2.7952e-04, -3.628e-05, 1.966e-06),
    13: (-3.9793, -3.9003e-02, 1.5563e-02, -2.5701e-03, -2.2561e-04, 2.1584e-04, -3.7361e-05, 2.0433e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215962B2/embodiment-11")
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
