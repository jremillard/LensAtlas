"""US9182573B1/embodiment-6: miniature camera lens, 5 elements, 2.978 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.978 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.015, 0.4, (1.544, 55.9)),  # 1: stop
    (4.839, 0.22, None),
    (2.606, 0.22, (1.65, 21.4)),
    (1.884, 0.14, None),
    (9.614, 0.72, (1.533, 55.7)),  # 5
    (-1.874, 0.45, None),
    (-0.52, 0.22, (1.65, 21.4)),
    (-0.753, 0.03, None),
    (1.055, 0.83, (1.544, 55.9)),
    (1.19, 0.41, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.5988, 5.3228e-02, -2.8536e-02, 1.1658e-01, -4.5442e-01, 6.573e-01, -3.7589e-01, 0.0),
    2: (-69.395, -3.1413e-02, -2.8939e-02, -3.6944e-02, 1.9119e-02, -6.3199e-02, 5.5646e-02, -6.3037e-02),
    3: (-6.4913, -2.8797e-01, 9.5227e-02, -5.3124e-02, -2.8086e-01, 5.0349e-01, -3.5586e-01, 0.0),
    4: (1.4181, -3.2068e-01, 1.136e-01, -1.2386e-01, 6.2423e-02, -4.6362e-02, 9.9371e-03, 0.0),
    5: (24.54, -7.4252e-02, -3.8947e-02, 1.9389e-02, -1.0012e-01, 1.3185e-01, -3.8947e-02, 0.0),
    6: (0.30184, -9.4529e-02, 5.7925e-02, -1.9757e-01, 2.9331e-01, -1.8935e-01, 5.0423e-02, 0.0),
    7: (-3.1818, -2.317e-01, 4.1901e-02, 1.4395e-01, 3.2088e-02, -1.3636e-01, 4.6274e-02, 0.0),
    8: (-2.9989, -1.2313e-01, -1.3239e-02, 1.2286e-01, -2.1549e-02, -4.2833e-02, 1.6441e-02, 0.0),
    9: (-8.1413, -7.2473e-02, -8.3644e-03, -1.3865e-03, 4.2681e-03, -2.362e-03, 4.2696e-04, 0.0),
    10: (-5.1454, -2.0985e-02, -1.3366e-02, 8.2938e-03, -2.3263e-03, 3.0755e-04, -1.6051e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182573B1/embodiment-6")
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
