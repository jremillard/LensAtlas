"""US10571660B2/embodiment-3: wide-angle lens, 5 elements, 2.09 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.09 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.012, None),  # 1: stop
    (2.009, 0.33, (1.544, 55.9)),
    (-7.407, 0.002, None),
    (INF, 0.176, None),
    (-2.992, 0.565, (1.544, 55.9)),  # 5
    (-1.183, 0.155, None),
    (-0.475, 0.302, (1.66, 20.4)),
    (-0.571, 0.03, None),
    (1.594, 0.3, (1.66, 20.4)),
    (0.551, 0.034, None),  # 10
    (0.562, 0.5, (1.544, 55.9)),
    (1.299, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.85017, -1.5778e-01, -7.1393e-01, 2.4351e+00, -1.1072e+01, 0.0, 0.0, 0.0),
    3: (-67.961, -4.3776e-01, -9.6072e-01, 9.8665e-02, -2.9407e+00, 0.0, 0.0, 0.0),
    5: (-77.49, -8.5737e-01, 9.3357e-02, 5.5133e-01, -2.5748e+01, 5.8337e+01, -3.2228e+01, 0.0),
    6: (-19.667, -1.5214e+00, 2.1848e+00, -1.6514e+00, -7.3809e-01, 1.5877e+00, -5.1284e-01, -1.2251e-01),
    7: (-1.9727, -1.0923e+00, 2.4193e+00, -1.6779e+00, 1.6013e+00, -1.8571e+00, 8.5569e-01, 0.0),
    8: (-2.7726, -7.2731e-01, 1.5257e+00, -1.8504e+00, 1.7061e+00, -5.5031e-01, 1.2101e-02, -2.662e-03),
    9: (-1.0, -2.192e-01, -2.7033e-01, 3.9291e-01, -1.9076e-01, 1.782e-02, 0.0, 0.0),
    10: (-5.2535, -1.3316e-01, -1.1803e-01, 2.255e-01, -1.5062e-01, 5.192e-02, -9.0997e-03, 6.2899e-04),
    11: (-4.8179, -1.8894e-01, 1.1186e-01, -6.6405e-02, 3.1729e-02, -8.7741e-03, 1.238e-03, -6.9806e-05),
    12: (-8.1416, -6.3544e-03, -2.686e-02, 7.0059e-03, 9.5399e-04, -9.9659e-04, 2.1521e-04, -1.49e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571660B2/embodiment-3")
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
