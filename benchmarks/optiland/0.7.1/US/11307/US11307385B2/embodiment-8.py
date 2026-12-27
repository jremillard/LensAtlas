"""US11307385B2/embodiment-8: wide-angle lens, 4 elements, 0.83 mm, f/2.04. Optiland 0.7.1.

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
EPD = 0.83 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.033, 0.357, (1.545, 56.1)),  # 1
    (-6.034, 0.823, None),
    (INF, 0.04, None),  # 3: stop
    (2.695, 0.462, (1.534, 55.9)),
    (0.896, 0.041, None),  # 5
    (0.459, 0.594, (1.544, 56)),
    (-0.426, -0.235, None),
    (INF, 0.265, None),
    (-1.541, 0.28, (1.66, 20.4)),
    (0.787, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-14.094, 7.7376e-01, -1.216e+00, 1.5463e+00, -1.3282e+00, 7.526e-01, -2.5451e-01, 3.6887e-02),
    2: (0.0, 2.2282e+00, -5.5493e+00, 3.152e+01, -1.5145e+02, 4.413e+02, -6.3509e+02, 3.42e+02),
    4: (0.14774, -3.132e-01, -3.0935e+01, 5.0202e+02, -4.2794e+03, 1.233e+04, 0.0, 0.0),
    5: (-15.544, -6.8169e+00, 4.618e+01, -3.9737e+02, 2.0791e+03, -5.6964e+03, 6.2561e+03, 0.0),
    6: (-6.0144, -7.8891e-01, 4.7488e+00, -7.8263e+01, 2.9128e+02, -3.0811e+02, 0.0, 0.0),
    7: (-7.3779, 6.4039e-03, 2.3098e-01, -8.8467e+01, 5.727e+02, -1.4213e+03, 1.2996e+03, 0.0),
    9: (0.078691, 2.8241e+00, -4.7676e+01, 1.9882e+02, -1.4509e+02, -9.7214e+02, 2.3927e+03, -1.5916e+03),
    10: (-14.774, -5.6449e-01, -4.313e+00, 3.4608e+01, -9.6861e+01, 1.3429e+02, -9.277e+01, 2.5314e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11307385B2/embodiment-8")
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
