"""US11237362B2/embodiment-6: wide-angle lens, 4 elements, 0.95 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.95 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.007, 0.254, (1.545, 56.1)),  # 1
    (1.179, 0.207, None),
    (INF, 0.107, None),  # 3: stop
    (-3.655, 0.814, (1.544, 56)),
    (-0.927, 0.2, None),  # 5
    (INF, -0.17, None),
    (1.396, 1.008, (1.544, 56)),
    (-0.435, 0.07, None),
    (-0.316, 0.387, (1.669, 19.4)),
    (-0.704, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.1705, 2.9678e+00, -1.6485e+01, 1.0267e+02, -4.6809e+02, 1.3561e+03, -2.1581e+03, 1.4061e+03, 0.0, 0.0),
    2: (0.0, 2.6156e+00, 2.0574e+02, -9.6418e+03, 2.4694e+05, -3.6417e+06, 3.0824e+07, -1.3702e+08, 2.4485e+08, 0.0),
    4: (0.0, 7.3589e-01, 1.9551e+00, 2.3081e+00, -3.1195e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -6.3194e-01, 5.1275e+00, -2.1236e+01, 4.3079e+01, -3.1132e+01, 3.0159e+00, 0.0, 0.0, 0.0),
    7: (-30.211, 5.3831e-01, 3.5417e-01, -1.1617e+01, 5.3037e+01, -1.345e+02, 1.9797e+02, -1.534e+02, 4.7583e+01, 0.0),
    8: (-4.9961, -2.1406e+00, 1.7583e+01, -8.4809e+01, 2.3971e+02, -4.0758e+02, 4.0817e+02, -2.1862e+02, 4.7429e+01, 0.0),
    9: (-2.4349, -3.4146e-01, 7.8338e+00, -4.2327e+01, 1.1589e+02, -1.6913e+02, 1.1183e+02, 8.6334e+00, -5.1793e+01, 1.9667e+01),
    10: (-0.86964, 1.1171e+00, 3.304e-01, -6.0965e+00, 2.7017e+01, -7.4845e+01, 1.3663e+02, -1.5964e+02, 1.0556e+02, -2.9331e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-6")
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
