"""US9632286B2/embodiment-4: miniature camera lens, 4 elements, 2.325 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 6000.0
STOP = 1
EPD = 2.325 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04798, None),  # 1: stop
    (1.65762, 0.60657, (1.544, 56.09)),
    (-37.99993, 0.22443, None),
    (11.47068, 0.18046, (1.642, 22.46)),
    (4.75599, 0.15882, None),  # 5
    (-0.94962, 0.42324, (1.544, 56.09)),
    (-0.70687, 0.025, None),
    (1.51309, 0.57126, (1.544, 56.09)),
    (0.9, 0.25806, None),
    (INF, 0.22, (1.517, 64.13)),  # 10
    (INF, 0.67999, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.8302854, -1.765227e-01, 9.834476e-01, -6.643524e+00, 1.7997e+01, -1.945207e+01, 0.0, 0.0, 0.0, 0.0),
    3: (48.81834, -5.806911e-01, 2.011327e+00, -1.272646e+01, 3.873696e+01, -5.406364e+01, 2.684134e+01, 0.0, 0.0, 0.0),
    4: (0.0, -1.071184e+00, 1.832236e+00, -2.322934e+01, 9.778167e+01, -1.531875e+02, 8.257803e+01, 0.0, 0.0, 0.0),
    5: (-0.191248, -3.020078e-01, 9.194236e-02, -3.651488e+00, 1.355828e+01, -1.595777e+01, 6.015506e+00, 0.0, 0.0, 0.0),
    6: (0.0, 1.096976e+00, -3.43516e-01, -1.571292e+00, 2.444153e+00, -6.334892e-01, -4.743407e-02, 0.0, 0.0, 0.0),
    7: (-3.82309, -4.996979e-01, 3.961761e-01, -7.786261e-02, 6.491055e+00, -2.860788e+01, 6.485186e+01, -8.789851e+01, 6.570013e+01, -2.031346e+01),
    8: (0.0, -2.299544e-01, -1.682606e+00, 6.232887e+00, -1.184832e+01, 1.360466e+01, -9.704043e+00, 4.168711e+00, -9.773318e-01, 9.49094e-02),
    9: (-3.580216, -3.274147e-01, 2.892954e-01, -1.179757e-01, -6.171716e-02, 9.763648e-02, -4.829427e-02, 1.112743e-02, -1.011352e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9632286B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
