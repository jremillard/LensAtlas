"""US10627603B2/embodiment-3: miniature camera lens, 6 elements, 7.29 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.29 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.164, 0.746, (1.544, 55.9)),  # 1
    (5.789, 0.389, None),
    (INF, -0.193, None),  # 3: stop
    (11.991, 0.493, (1.544, 55.9)),
    (-8.316, 0.128, None),  # 5
    (5.289, 0.307, (1.669, 19.5)),
    (2.4, 2.177, None),
    (15.842, 0.631, (1.639, 23.5)),
    (9.495, 0.346, None),
    (-14.093, 0.23, (1.544, 55.9)),  # 10
    (2.969, 0.154, None),
    (4.422, 0.658, (1.669, 19.5)),
    (15.972, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.387, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.086122, -1.5239e-03, 4.9279e-04, 1.1462e-04, 4.0637e-05, 3.5074e-05, 0.0, 0.0),
    2: (-9.335, 2.6303e-03, 1.0439e-02, -1.0354e-03, 2.1796e-04, 2.1874e-04, 0.0, 0.0),
    4: (51.713, -1.5169e-03, 1.641e-02, -7.882e-03, 2.6631e-03, -2.9534e-04, 2.5524e-05, 0.0),
    5: (-20.837, 1.6656e-02, -7.0469e-03, 2.8092e-03, -8.9614e-04, 3.6459e-04, -4.0259e-05, 0.0),
    6: (-90.0, 2.2979e-02, -6.7694e-02, 7.847e-02, -4.7471e-02, 1.598e-02, -2.3259e-03, 0.0),
    7: (-1.8161, -4.5561e-02, 2.5848e-02, 5.4182e-03, -5.3288e-03, 1.8472e-03, 0.0, 0.0),
    8: (90.0, -2.6423e-02, -4.3673e-02, 2.9082e-02, -1.3396e-02, 2.0597e-03, 0.0, 0.0),
    9: (-17.305, -2.4937e-02, -2.4341e-02, -4.5467e-03, 1.2492e-02, -6.1062e-03, 1.1957e-03, -7.7985e-05),
    10: (50.006, -1.9264e-01, 1.3337e-01, -9.5552e-02, 5.599e-02, -1.994e-02, 3.6077e-03, -2.5258e-04),
    11: (-27.698, -1.2236e-01, 6.8148e-02, -2.7161e-02, 7.9942e-03, -1.6574e-03, 2.0081e-04, -1.024e-05),
    12: (0.93268, -1.0128e-01, 7.2767e-02, -4.2154e-02, 1.2802e-02, -2.0314e-03, 1.6177e-04, -5.1307e-06),
    13: (-9.9579, -9.3145e-02, 6.2649e-02, -2.941e-02, 7.2751e-03, -9.1178e-04, 5.3008e-05, -1.028e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-3")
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
