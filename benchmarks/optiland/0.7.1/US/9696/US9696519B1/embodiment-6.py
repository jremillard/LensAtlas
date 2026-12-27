"""US9696519B1/embodiment-6: wide-angle lens, 5 elements, 1.88 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.88 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.929, 0.3, (1.544, 55.9)),  # 1
    (90.818, 0.551, None),
    (INF, 0.025, None),  # 3: stop
    (36.192, 0.891, (1.544, 55.9)),
    (-0.898, 0.031, None),  # 5
    (2.476, 0.25, (1.639, 23.5)),
    (1.204, 0.217, None),
    (-5.475, 1.161, (1.544, 55.9)),
    (-0.863, 0.156, None),
    (1.371, 0.3, (1.639, 23.5)),  # 10
    (0.603, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-51.42, 2.1127e-01, -1.6122e-01, 9.2565e-02, -3.3359e-02, 0.0, 0.0, 0.0),
    2: (20.0, 5.5573e-01, -6.258e-01, 7.4185e-01, -3.945e-01, 4.9157e-03, 0.0, 0.0),
    4: (-74.85, -1.1867e-01, -3.2695e-01, 6.0112e-01, -2.51e+00, 0.0, 0.0, 0.0),
    5: (-1.3649, -4.4062e-02, 5.5863e-02, -7.9819e-01, 1.3323e+00, -1.1085e+00, 0.0, 0.0),
    6: (-1.2954, -3.9805e-01, 3.9835e-01, -2.4878e-01, 3.6988e-02, 1.6968e-02, 0.0, 0.0),
    7: (-1.5056, -3.9659e-01, 4.444e-01, -3.1225e-01, 1.2478e-01, -2.2626e-02, 4.535e-04, 1.1733e-03),
    8: (-4.9986, 3.0712e-01, -4.2682e-01, 4.462e-01, -2.9023e-01, 1.0817e-01, -1.9819e-02, -3.2311e-05),
    9: (-0.92503, 3.3264e-01, -4.0747e-01, 3.6777e-01, -2.1223e-01, 7.2987e-02, -1.0387e-02, 0.0),
    10: (-15.125, -2.29e-01, 9.5703e-03, 3.3828e-02, -2.2585e-02, 8.5888e-03, -1.2336e-03, 0.0),
    11: (-3.9176, -2.1423e-01, 1.4216e-01, -7.1977e-02, 2.465e-02, -5.3438e-03, 6.4719e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9696519B1/embodiment-6")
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
