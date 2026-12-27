"""US10073249B2/embodiment-8: miniature camera lens, 6 elements, 2.02 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.02 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.687, 0.5, (1.544, 55.9)),  # 1
    (-1.81, 0.472, None),
    (INF, -0.091, None),  # 3: stop
    (1.371, 0.538, (1.544, 55.9)),
    (-4.549, 0.344, None),  # 5
    (-1.095, 0.24, (1.64, 23.3)),
    (-1.091, 0.03, None),
    (-0.818, 0.499, (1.544, 55.9)),
    (-0.616, 0.288, None),
    (-0.664, 0.352, (1.64, 23.3)),  # 10
    (-0.679, 0.03, None),
    (3.788, 0.35, (1.64, 23.3)),
    (0.856, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.088, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.8455, 1.4843e-02, 1.1601e-03, 1.2216e-04, 9.6288e-04, -3.9061e-04, 0.0, 0.0),
    2: (-6.4994, 5.4886e-03, 5.3318e-03, 1.3163e-02, -4.128e-03, -2.1335e-04, 0.0, 0.0),
    4: (0.57027, 2.8492e-02, -2.0112e-01, 3.5205e-01, -2.0805e+00, 5.1214e-01, -8.4253e-01, 0.0),
    5: (1.0, -1.4255e-01, -6.7977e-01, 2.0529e+00, -6.8259e+00, 6.649e+00, -3.7835e+00, 0.0),
    6: (-2.3791, -6.2689e-01, -3.8069e-02, -2.2083e+00, 8.9886e+00, -1.4236e+01, 7.866e+00, 0.0),
    7: (-50.0, -2.4133e-02, 4.0095e-01, -1.1579e+00, 1.4765e+00, -1.3777e+00, 5.3086e-01, 0.0),
    8: (-28.703, 1.0269e-01, 9.5798e-02, -8.4598e-02, -4.3876e-01, 2.6767e-01, -6.4012e-02, 0.0),
    9: (-4.9094, -6.7248e-01, 1.1001e+00, -8.9725e-01, 5.7528e-01, -5.1121e-02, 0.0, 0.0),
    10: (-8.3229, -2.9662e-01, 1.2285e+00, -1.73e+00, 1.4453e+00, -7.8973e-01, 2.6958e-01, -4.3538e-02),
    11: (-5.4902, -2.5031e-01, 7.0559e-01, -7.9393e-01, 5.9509e-01, -2.6633e-01, 6.0374e-02, -5.2845e-03),
    12: (-9.5149, -2.6555e-01, 6.1805e-02, -7.5944e-03, 1.1791e-02, 1.7571e-03, -1.6464e-04, -9.272e-04),
    13: (-5.4816, -1.5119e-01, 5.1411e-02, -1.3276e-02, 1.2922e-03, 3.964e-04, -7.3042e-05, -8.576e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-8")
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
