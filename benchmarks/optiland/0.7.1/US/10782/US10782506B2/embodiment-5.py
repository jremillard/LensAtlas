"""US10782506B2/embodiment-5: miniature camera lens, 6 elements, 1.04 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.04 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.686, 0.4, (1.772, 49.6)),  # 1
    (1.138, 1.112, None),
    (-2.883, 1.267, (1.544, 56)),
    (-0.886, 0.03, None),
    (5.021, 0.3, (1.544, 56)),  # 5
    (8.927, -0.056, None),
    (INF, 0.467, None),  # 7: stop
    (4.124, 0.545, (1.544, 56)),
    (-1.161, 0.137, None),
    (-0.442, 0.26, (1.66, 20.4)),  # 10
    (-1.241, 0.058, None),
    (1.03, 0.418, (1.544, 56)),
    (4.671, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.652, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.24651, -1.2155e-01, 2.198e-02, 3.5614e-02, 2.454e-02, -2.3345e-02, 0.0, 0.0),
    4: (-2.5979, 3.0336e-01, -9.5831e-01, 2.1115e+00, -2.5659e+00, 1.4789e+00, 0.0, 0.0),
    5: (-6.9507, -1.4564e-01, 6.7138e-01, -3.6475e+00, 7.5622e+00, -7.3583e+00, 0.0, 0.0),
    6: (15.217, -1.1974e+00, 2.6741e+00, -5.5773e+00, 6.0555e+00, -2.6877e+00, 0.0, 0.0),
    8: (-16.075, -3.3081e-01, -7.7425e-02, 3.7411e+00, -1.3155e+01, 1.2909e+01, 0.0, 0.0),
    9: (-0.18109, -1.5186e-01, 7.2148e-01, -5.0959e+00, 8.3864e+00, -3.2362e+00, 0.0, 0.0),
    10: (-3.0895, -3.7292e-01, 1.5504e+00, -9.1921e+00, 2.0421e+01, -1.3857e+01, 1.3593e-01, 0.0),
    11: (-23.79, -2.186e-01, 1.6651e+00, -5.6014e+00, 1.1264e+01, -1.0591e+01, 3.6652e+00, 0.0),
    12: (-2.7794, -5.6866e-01, 1.4422e+00, -2.7778e+00, 3.452e+00, -2.4824e+00, 9.4417e-01, -1.4863e-01),
    13: (-0.000016907, 5.0383e-02, -1.6696e-01, 1.6806e-01, -2.1307e-01, 2.5022e-01, -1.4283e-01, 2.8816e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782506B2/embodiment-5")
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
