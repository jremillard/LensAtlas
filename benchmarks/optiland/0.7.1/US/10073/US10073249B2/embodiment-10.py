"""US10073249B2/embodiment-10: miniature camera lens, 6 elements, 2.8 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.777, 0.621, (1.634, 23.8)),  # 1
    (2.385, 0.17, None),
    (INF, -0.12, None),  # 3: stop
    (1.67, 0.431, (1.544, 56)),
    (8.635, 0.315, None),  # 5
    (-18.28, 0.251, (1.53, 55.8)),
    (-2.578, 0.1, None),
    (-1.735, 0.579, (1.544, 56)),
    (-0.949, 0.1, None),
    (-0.807, 0.612, (1.535, 55.8)),  # 10
    (-0.771, 0.03, None),
    (2.469, 0.596, (1.639, 23.5)),
    (0.828, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.512, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.928, 2.1411e-02, 7.9495e-03, -5.194e-03, 4.7991e-03, -7.8517e-04, 0.0, 0.0),
    2: (-3.688, 5.1158e-02, 1.083e-01, -1.2123e-01, 3.4677e-01, 9.0698e-05, 0.0, 0.0),
    4: (-0.98984, -3.9717e-02, 1.8533e-01, -3.7656e-01, 2.8087e-01, 5.1214e-01, -8.4253e-01, 0.0),
    5: (-50.0, -4.0661e-02, -5.4123e-01, 1.8426e+00, -5.2065e+00, 6.649e+00, -3.7835e+00, 0.0),
    6: (1.0, -3.2125e-01, 3.5969e-01, -3.486e+00, 8.9775e+00, -1.4236e+01, 7.866e+00, 0.0),
    7: (1.0, -1.922e-01, 3.5078e-01, -1.0708e+00, 1.6695e+00, -1.3783e+00, 5.2781e-01, 0.0),
    8: (-4.2752, -1.0616e-01, 2.1664e-01, 1.0763e-01, -3.71e-01, 2.4863e-01, -6.4347e-02, 0.0),
    9: (-3.5814, -4.7958e-01, 1.0699e+00, -1.1006e+00, 4.7726e-01, -5.0907e-02, 0.0, 0.0),
    10: (-1.9183, -3.3643e-01, 1.2281e+00, -1.7421e+00, 1.4656e+00, -7.9045e-01, 2.6947e-01, -4.3651e-02),
    11: (-3.4935, -3.933e-01, 6.5227e-01, -7.8565e-01, 6.0398e-01, -2.6561e-01, 6.0353e-02, -5.0462e-03),
    12: (-1.5033, -1.9515e-01, 5.6823e-02, -1.646e-02, 2.3273e-03, -6.2524e-04, 2.4011e-04, -3.1037e-06),
    13: (-4.4539, -8.4148e-02, 3.1629e-02, -8.9972e-03, 1.2753e-03, -3.7641e-05, -1.2037e-05, 1.1773e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-10")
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
