"""US9366847B2/embodiment-8: miniature camera lens, 7 elements, 5.42 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -100.0
STOP = 1
EPD = 5.42 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.299, None),  # 1: stop
    (2.126, 0.586, (1.544, 55.9)),
    (35.69, 0.152, None),
    (-123.305, 0.24, (1.639, 23.5)),
    (6.004, 0.275, None),  # 5
    (19.42, 0.501, (1.544, 55.9)),
    (-63.149, 0.085, None),
    (7.941, 0.291, (1.544, 55.9)),
    (17.484, 0.545, None),
    (-3.202, 0.3, (1.639, 23.5)),  # 10
    (-2.507, 0.228, None),
    (-5.237, 1.002, (1.639, 23.5)),
    (-75.68, 0.05, None),
    (2.405, 0.803, (1.535, 55.7)),
    (1.721, 0.5, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.726, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.84792, -1.2217e-02, -9.6481e-03, 9.2871e-03, -1.7884e-02, 1.1448e-02, -4.1224e-03, 0.0),
    3: (-50.0, -3.4832e-02, 2.7307e-02, -2.5878e-02, 1.5484e-02, -7.1978e-03, 8.9157e-04, 0.0),
    4: (-50.0, -6.8738e-02, 8.6151e-02, -4.8806e-02, 1.7252e-02, -2.2554e-04, -7.5028e-04, 0.0),
    5: (3.0, -5.1022e-02, 6.6668e-02, -3.8122e-02, 1.3892e-02, 1.306e-03, -7.2811e-05, 0.0),
    6: (-50.0, -1.9883e-02, -1.7993e-02, 3.3538e-03, -5.8137e-03, 5.6484e-03, 9.1087e-05, 0.0),
    7: (3.0, -8.6021e-02, 1.8783e-02, -1.0889e-02, -2.448e-03, 6.819e-03, -2.1598e-03, 0.0),
    8: (-31.927, -1.252e-01, 2.4221e-02, 6.939e-03, 3.9572e-04, -4.9412e-03, 1.4476e-03, 0.0),
    9: (-20.0, -5.2992e-02, -9.896e-03, 2.537e-02, -8.8653e-03, -2.537e-03, 1.0848e-03, 0.0),
    10: (1.3188, 8.8621e-02, -1.2699e-01, 1.0551e-01, -5.5011e-02, 1.6219e-02, -2.6315e-03, -1.0959e-05),
    11: (-4.1566, 1.845e-01, -2.9164e-01, 2.3118e-01, -1.2069e-01, 4.2992e-02, -1.0135e-02, 1.1654e-03),
    12: (-20.0, 2.0036e-01, -2.8545e-01, 2.187e-01, -1.211e-01, 4.5063e-02, -1.0025e-02, 9.7469e-04),
    13: (3.0, 6.2486e-02, -5.4661e-02, 2.0497e-02, -4.5895e-03, 6.1766e-04, -4.6399e-05, 1.4967e-06),
    14: (-1.8695, -1.1617e-01, 1.9734e-02, -5.5266e-04, -2.0462e-04, 2.2917e-05, -6.6368e-07, -1.272e-08),
    15: (-5.1032, -5.1914e-02, 8.9068e-03, -7.1281e-04, -5.9099e-05, 1.7836e-05, -1.3597e-06, 3.4399e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366847B2/embodiment-8")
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
    lens.surfaces.add(index=len(table) + 1, radius=IMAGE_RADIUS)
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
