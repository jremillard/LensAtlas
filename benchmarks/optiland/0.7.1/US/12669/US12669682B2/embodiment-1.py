"""US12669682B2/embodiment-1: camera lens, 6 elements, 12.22 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 12.22 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.564, None),  # 1: stop
    (4.2381, 1.855, (1.734, 51.5)),
    (20.7238, 0.05, None),
    (4.1518, 0.3, (1.66, 20.4)),
    (2.6752, 1.27, None),  # 5
    (-35.7143, 0.435, (1.639, 23.5)),
    (14.2188, 0.233, None),
    (INF, 0.267, None),
    (16.0403, 1.035, (1.587, 28.3)),
    (-16.8467, -0.668, None),  # 10
    (INF, 1.056, None),
    (-1.8447, 0.366, (1.566, 37.4)),
    (-2.5625, 0.102, None),
    (3.6994, 0.798, (1.535, 55.9)),
    (6.0091, 4.792, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.906, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    4: (-0.478884, -1.71443836e-02, 2.67105784e-03, -9.71888832e-04, 6.43204378e-04, -3.59944896e-04, 1.39480284e-04, -3.70876799e-05, 6.77272208e-06, -8.35720074e-07, 6.65973099e-08, -3.09310948e-09, 6.35720838e-11),
    5: (-0.059096, -2.1633792e-02, 1.65038642e-03, 7.38521921e-05, -3.34672974e-04, 1.54879669e-04, -4.49424051e-05, 8.71946263e-06, -1.1475349e-06, 9.74569603e-08, -4.52050515e-09, 6.64581432e-11, 0.0),
    6: (-74.8491, -1.13990894e-02, 3.75591183e-03, -9.06182588e-04, 1.13308403e-04, -6.19218476e-05, 4.76697578e-05, -1.7962558e-05, 3.79388502e-06, -4.57272444e-07, 2.8641304e-08, -6.89479119e-10, 0.0),
    7: (36.4632, -2.04269101e-02, 5.40163333e-03, 1.16967739e-03, -2.55073191e-03, 1.73623757e-03, -7.27300757e-04, 1.98888288e-04, -3.42960091e-05, 3.38076941e-06, -1.45375355e-07, 0.0, 0.0),
    9: (44.5099, -1.97417287e-02, 3.15621099e-03, -3.17146186e-05, 2.35727217e-04, -3.99770867e-04, 1.93941921e-04, -4.69731127e-05, 5.82068639e-06, -2.94666899e-07, 0.0, 0.0, 0.0),
    10: (-57.4427, -1.69945068e-02, -6.54840785e-03, 9.72052586e-03, -6.51571374e-03, 3.21973698e-03, -1.27711741e-03, 3.68600825e-04, -7.08121268e-05, 8.49223017e-06, -5.75884169e-07, 1.69020776e-08, 0.0),
    12: (-1.09428, 8.49768258e-02, -9.46113555e-02, 9.14601826e-02, -6.04462813e-02, 2.78992312e-02, -9.26609728e-03, 2.24430608e-03, -3.9508302e-04, 4.94513399e-05, -4.18265954e-06, 2.14266027e-07, -5.00433142e-09),
    13: (-1.07208, 1.64596201e-02, -1.36683606e-02, 2.03318238e-02, -1.31507256e-02, 4.53396004e-03, -7.5771249e-04, -3.44495552e-06, 2.78364897e-05, -5.76572423e-06, 5.81900092e-07, -3.05147984e-08, 6.66051688e-10),
    14: (0.0834837, -8.579155e-02, 4.14351936e-02, -1.89431454e-02, 6.43992761e-03, -1.5850022e-03, 2.88142824e-04, -3.93553842e-05, 4.03493842e-06, -3.01775702e-07, 1.54330384e-08, -4.7724135e-10, 6.66260772e-12),
    15: (1.20754, -3.10631892e-02, 3.76986704e-03, 1.12643312e-03, -1.21865145e-03, 5.1712585e-04, -1.35983071e-04, 2.40834512e-05, -2.93072162e-06, 2.42174072e-07, -1.29932066e-08, 4.08321927e-10, -5.70432087e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12669682B2/embodiment-1")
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
