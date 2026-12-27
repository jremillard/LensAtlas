"""US9250420B2/embodiment-1: miniature camera lens, 5 elements, 2.89 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.103, None),  # 1: stop
    (1.428, 0.241, (1.544, 55.9)),
    (1.38, 0.195, None),
    (INF, -0.064, None),
    (4.474, 0.569, (1.544, 55.9)),  # 5
    (-1.522, 0.03, None),
    (3.032, 0.23, (1.64, 23.3)),
    (1.427, 0.665, None),
    (-1.136, 0.527, (1.544, 55.9)),
    (-0.773, 0.03, None),  # 10
    (1.887, 0.544, (1.64, 23.3)),
    (0.925, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.428, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2674, -3.3778e-02, 2.9566e-02, -8.3571e-01, 1.0942e+00, -6.789e-01, 0.0, 0.0),
    3: (-0.71903, -9.5008e-04, -9.1849e-02, -4.7355e-01, 8.7037e-01, -6.6564e-01, 0.0, 0.0),
    5: (-99.0, 1.727e-01, -1.3872e-01, -2.5014e-01, 1.6099e+00, -2.1622e+00, 9.3497e-01, 0.0),
    6: (-8.2943, -1.7255e-01, -1.4313e-01, 1.0022e+00, -2.5049e+00, 3.1061e+00, -1.2953e+00, 0.0),
    7: (-7.1335, -1.909e-01, 7.1017e-02, -6.3821e-02, -1.5437e-01, 5.0524e-01, -3.785e-01, 0.0),
    8: (-1.6495, -2.9438e-01, 4.4999e-01, -7.3205e-01, 7.8588e-01, -4.4146e-01, 8.9052e-02, 0.0),
    9: (-2.4482, 1.5649e-02, -4.2104e-01, 1.0388e+00, -1.2602e+00, 1.0086e+00, -4.4227e-01, 7.1003e-02),
    10: (-1.4372, 1.7451e-01, -6.8025e-01, 1.302e+00, -1.5723e+00, 1.1906e+00, -4.673e-01, 7.121e-02),
    11: (-1.2409, -2.0774e-01, 1.3401e-01, -6.3093e-02, 1.9169e-02, -3.4638e-03, 3.3763e-04, -1.3848e-05),
    12: (-5.7696, -7.1913e-02, 3.5796e-02, -1.3126e-02, 2.9407e-03, -3.9837e-04, 3.1869e-05, -1.2626e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9250420B2/embodiment-1")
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
