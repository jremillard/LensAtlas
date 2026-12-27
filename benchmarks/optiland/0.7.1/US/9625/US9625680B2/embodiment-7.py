"""US9625680B2/embodiment-7: wide-angle lens, 5 elements, 2.63 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.63 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (2.202, 0.393, (1.544, 55.9)),
    (30.913, 0.252, None),
    (-10.024, 0.449, (1.544, 55.9)),
    (-1.355, 0.134, None),  # 5
    (-0.625, 0.558, (1.514, 56.8)),
    (-0.925, 0.05, None),
    (-1.457, 0.283, (1.64, 23.3)),
    (-2.901, 0.05, None),
    (0.952, 0.65, (1.544, 55.9)),  # 10
    (1.249, 0.9, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.4327, -4.0079e-02, 6.3218e-01, -2.4009e+01, 2.6905e+02, -1.4551e+03, 3.8033e+03, -3.8582e+03),
    3: (-1.0, -1.9236e-01, 9.0679e-02, -3.6249e+00, 2.0269e+01, -7.1546e+01, 1.3512e+02, -1.0578e+02),
    4: (5.0, -7.0399e-02, -1.6038e+00, 4.2459e+00, -1.3819e+01, 8.66e+00, 8.9198e+00, 0.0),
    5: (-7.9032, 1.2121e-01, -2.8824e+00, 1.3882e+01, -4.2953e+01, 7.5287e+01, -7.0845e+01, 2.7729e+01),
    6: (-3.561, -3.3073e-01, -1.3284e-01, 1.787e+00, 1.031e+00, -7.6744e+00, 7.6881e+00, -2.4823e+00),
    7: (-0.5069, -2.902e+00, 1.3916e+01, -3.6756e+01, 5.8119e+01, -5.2249e+01, 2.4546e+01, -4.713e+00),
    8: (-1.0, -3.3078e+00, 1.1967e+01, -2.4227e+01, 2.8718e+01, -1.9432e+01, 6.9961e+00, -1.0804e+00),
    9: (-9.7752, -1.1959e+00, 2.801e+00, -3.8205e+00, 3.0807e+00, -1.4112e+00, 3.4412e-01, -3.5489e-02),
    10: (-10.098, 1.8388e-01, -2.0655e-01, 9.9153e-02, -2.5501e-02, 3.4152e-03, -1.8707e-04, 0.0),
    11: (-4.2747, 6.0747e-02, -7.5716e-02, 3.1635e-02, -6.6902e-03, 7.1233e-04, -3.0511e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9625680B2/embodiment-7")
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
