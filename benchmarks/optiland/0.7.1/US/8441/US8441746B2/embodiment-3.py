"""US8441746B2/embodiment-3: miniature camera lens, 6 elements, 1.35 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.35 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.61, 1.17, (1.804, 46.6)),  # 1
    (2.684, 2.402, None),
    (-4.0586, 2.9, (1.621, 24.4)),
    (-1.1747, 0.1, None),
    (INF, 0.133, None),  # 5: stop
    (-1.23782, 0.45, (1.544, 55.9)),
    (2.53388, 0.1, None),
    (1.05523, 1.118, (1.53, 55.8)),
    (-0.83583, 0.107, None),
    (-0.69604, 0.367, (1.633, 23.4)),  # 10
    (15.7314, 0.115, None),
    (2.61844, 2.259, (1.544, 55.9)),
    (-1.6895, 0.437, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 0.326, None),  # 15
    (INF, 0.4, (1.516, 64.1)),
    (INF, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.12469, -1.23554e-02, 5.80075e-03, -5.52763e-04, -2.5042e-05, 2.85396e-19),
    4: (-8.57159, -2.62467e-02, 8.44455e-02, -7.75152e-02, 2.24772e-02, 2.8614e-19),
    6: (-20.2892, 1.87878e-01, -2.20824e-01, -4.93497e-04, -1.54041e-03, 2.8614e-19),
    7: (-2.22429, -2.86449e-01, -1.45821e-01, 1.78735e-01, -1.16315e-01, 2.8614e-19),
    8: (-5.94604, -1.10168e-01, -4.05342e-02, -6.52604e-02, -1.61016e-01, 2.8614e-19),
    9: (-2.23499, -2.8887e-03, -8.47161e-02, -1.82971e-03, -1.44949e-02, 2.8614e-19),
    10: (-2.43382, -3.95939e-02, -7.23182e-03, 1.56995e-02, 8.21342e-04, 2.8614e-19),
    11: (101.462, 5.12353e-02, 1.59703e-03, -1.05066e-02, 8.8087e-04, 0.0),
    12: (-28.069, 9.86456e-03, 2.33327e-03, 2.19647e-03, -9.13444e-04, 0.0),
    13: (-3.32964, -3.63099e-02, 1.20072e-02, -3.63125e-03, 8.57219e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441746B2/embodiment-3")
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
