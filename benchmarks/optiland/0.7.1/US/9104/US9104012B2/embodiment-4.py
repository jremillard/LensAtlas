"""US9104012B2/embodiment-4: miniature camera lens, 4 elements, 2.86 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.126, None),  # 1: stop
    (1.303, 0.559, (1.544, 55.9)),
    (70.605, 0.11, None),
    (-5.62, 0.329, (1.64, 23.3)),
    (9.51, 0.325, None),  # 5
    (-1.632, 0.356, (1.544, 55.9)),
    (-0.844, 0.509, None),
    (4.544, 0.3, (1.544, 55.9)),
    (1.013, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58901, 4.5764e-02, -3.8703e-01, 1.4401e+00, -2.5125e+00, 0.0, 0.0, 0.0),
    3: (-89.999, -2.3516e-01, -7.4819e-01, 6.9261e-01, -3.4858e-01, 0.0, 0.0, 0.0),
    4: (-68.458, -3.4366e-01, -6.8774e-01, 5.5027e-01, 1.6438e+00, -7.2849e-01, 0.0, 0.0),
    5: (55.303, 4.2896e-02, -5.5317e-01, 1.1682e+00, -1.2688e+00, 7.5415e-01, 0.0, 0.0),
    6: (2.8685, 2.6161e-01, -5.9308e-01, 1.4025e+00, -3.557e+00, 6.8595e+00, -6.7826e+00, 2.5435e+00),
    7: (-2.8397, -1.0152e-01, -6.8654e-01, 3.835e+00, -1.0602e+01, 1.6124e+01, -1.1554e+01, 3.0585e+00),
    8: (1.5428, -3.7849e-01, 1.7687e-01, 6.9189e-03, -3.2151e-02, 1.1843e-02, -1.8925e-03, 1.1776e-04),
    9: (-5.0722, -2.4718e-01, 1.7378e-01, -9.4553e-02, 3.3946e-02, -7.4485e-03, 8.5556e-04, -3.4037e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9104012B2/embodiment-4")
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
