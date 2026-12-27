"""US8922914B2/embodiment-1: miniature camera lens, 4 elements, 1.45 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.45 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.029, None),  # 1: stop
    (1.199, 0.352, (1.544, 55.9)),
    (-3.621, 0.123, None),
    (-6.81, 0.2, (1.64, 23.3)),
    (2.899, 0.087, None),  # 5
    (-0.8, 0.373, (1.544, 55.9)),
    (-0.361, 0.025, None),
    (0.666, 0.2, (1.544, 55.9)),
    (0.315, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.859, -1.6876e-01, -3.1097e+00, 1.5953e+01, -1.3186e+02, 0.0, 0.0, 0.0),
    3: (55.692, -1.848e+00, -2.2105e+00, 1.4446e+01, -3.3285e+01, 0.0, 0.0, 0.0),
    4: (16.995, -3.2421e+00, -1.2154e+01, 6.9511e+01, 6.3727e+01, -4.4086e+02, 0.0, 0.0),
    5: (-44.3, -5.3216e-02, -1.0599e+01, 5.1286e+01, -1.0342e+02, 5.4141e+01, 0.0, 0.0),
    6: (0.68903, 3.1014e+00, -3.1879e+00, -1.2125e+02, 1.0565e+03, -3.661e+03, 6.0601e+03, -3.9956e+03),
    7: (-3.9294, -2.757e+00, 1.055e+01, 1.1309e+01, -4.4497e+02, 2.2991e+03, -4.4517e+03, 2.9152e+03),
    8: (-2.875, -2.1465e+00, 7.9566e+00, -3.4378e+01, 1.0607e+02, -1.9155e+02, 1.8003e+02, -6.763e+01),
    9: (-4.2314, -7.7737e-01, 7.3126e-01, -3.5669e-01, 2.5075e-01, -7.3466e-01, 5.7981e-01, -9.2855e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922914B2/embodiment-1")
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
