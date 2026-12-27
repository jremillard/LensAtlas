"""US12468121B2/embodiment-1: wide-angle lens, 6 elements, 2.8 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.8 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.122, None),  # 1: stop
    (1.8802, 0.365, (1.545, 56.1)),
    (5.8213, 0.059, None),
    (INF, 0.269, None),
    (-9.9416, 0.192, (1.66, 20.4)),  # 5
    (8.0427, -0.025, None),
    (INF, 0.116, None),
    (3.8831, 0.692, (1.544, 56)),
    (-2.7882, 0.324, None),
    (-0.7302, 0.256, (1.686, 18.4)),  # 10
    (-1.2515, 0.02, None),
    (2.078, 0.373, (1.544, 56)),
    (193.4236, 0.032, None),
    (0.6627, 0.28, (1.534, 56)),
    (0.5924, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.504, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-3.11316, 4.44579667e-02, -7.72453119e-02, 1.05770324e-01, -2.18404957e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (32.8981, -9.00700631e-02, -1.00197832e-01, -2.92244476e-02, -1.24509696e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -3.19369019e-01, 3.47965911e-01, -9.4853035e-01, 1.41734e+00, -7.18489854e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-21.809, -4.29471919e-01, 6.44882158e-01, -1.16833575e+00, 1.47603612e+00, -6.64860149e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -9.11487948e-02, -7.6972457e-03, 5.124078e-03, 2.51524057e-03, -1.77828078e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.00963512, -1.25004068e-01, -7.17423839e-02, 5.47773116e-01, -1.05631645e+00, 9.30607592e-01, -3.78993576e-01, 5.24963687e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.00249, 7.51985055e-02, -8.05771041e-01, 4.57689537e+00, -1.20253452e+01, 1.92557114e+01, -2.04375396e+01, 1.48707188e+01, -7.23371822e+00, 2.11339038e+00, -2.77674264e-01, 0.0, 0.0, 0.0, 0.0),
    11: (-0.603111, -4.27957355e-01, 1.00935923e+00, -1.19905392e+00, 8.53472276e-01, -3.19513886e-01, 5.55878325e-02, -3.24145638e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-4.72645, -9.9969508e-03, 2.72579576e-01, -5.52851584e-01, 4.94513442e-01, -2.51728898e-01, 7.52097202e-02, -1.26567061e-02, 1.0234275e-03, -1.38509635e-05, -1.97724412e-06, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 2.96503621e-01, -1.53742125e-01, -1.02370823e-01, 9.4618435e-02, 3.36809238e-02, -7.88936832e-02, 4.98423297e-02, -1.75749499e-02, 3.82610229e-03, -5.11037399e-04, 3.84451822e-05, -1.24816255e-06, 0.0, 0.0),
    14: (-3.50732, 9.67491165e-02, -5.59987365e-01, 7.78789202e-01, -7.35709358e-01, 4.52349853e-01, -1.57676204e-01, 1.76420286e-02, 9.28330808e-03, -5.08458572e-03, 1.24444679e-03, -1.81737389e-04, 1.62641928e-05, -8.27164891e-07, 1.83777756e-08),
    15: (-2.04033, -1.78551034e-01, 1.10034748e-03, 9.46863478e-02, -1.15702221e-01, 9.0591639e-02, -4.96204034e-02, 1.91513964e-02, -5.21595022e-03, 9.95252853e-04, -1.30012507e-04, 1.10603399e-05, -5.51213112e-07, 1.21915029e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-1")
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
