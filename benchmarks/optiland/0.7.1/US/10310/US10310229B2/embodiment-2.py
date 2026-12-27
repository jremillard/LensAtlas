"""US10310229B2/embodiment-2: miniature camera lens, 6 elements, 3.95 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.95 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.325, 0.2, (1.66, 20.3)),  # 1
    (2.098, 0.369, None),
    (INF, -0.21, None),  # 3: stop
    (1.417, 0.609, (1.544, 55.9)),
    (-35.275, 0.052, None),  # 5
    (-11.423, 0.245, (1.66, 20.3)),
    (6.251, 0.324, None),
    (8.761, 0.299, (1.66, 20.3)),
    (19.016, 0.507, None),
    (-95.161, 0.4, (1.66, 20.3)),  # 10
    (11.249, 0.27, None),
    (2.0, 0.698, (1.534, 55.9)),
    (1.388, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.427, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.507, -7.3448e-02, -1.1558e-02, -9.8315e-03, 3.2691e-02, -1.7959e-02, 2.232e-03, 0.0),
    2: (-8.0706, -8.2364e-02, -4.4127e-02, 5.6952e-02, 7.9889e-03, -3.4313e-02, 1.4608e-02, -2.1546e-03),
    4: (-1.0795, -1.3643e-02, 8.0637e-03, 8.7113e-02, -2.1449e-01, 2.6497e-01, -1.4693e-01, 0.0),
    5: (-89.985, -2.2485e-02, 5.7222e-02, -4.6606e-01, 1.2404e+00, -1.3553e+00, 4.9183e-01, 0.0),
    6: (-90.0, -1.3245e-02, 1.2514e-01, -4.3261e-01, 1.1455e+00, -1.2778e+00, 4.9971e-01, 0.0),
    7: (-6.2575, 2.5266e-02, 1.1164e-01, -1.4654e-01, 3.0604e-01, -3.2906e-01, 1.6911e-01, 0.0),
    8: (-76.687, -1.1475e-01, 5.3844e-02, -2.5616e-01, 5.3033e-01, -7.2075e-01, 5.0922e-01, -1.2446e-01),
    9: (15.138, -1.1179e-01, 3.5275e-02, -1.4155e-01, 2.193e-01, -1.9552e-01, 8.2112e-02, 0.0),
    10: (-50.0, -9.5241e-02, -3.5873e-03, 1.9864e-01, -6.6732e-01, 8.107e-01, -4.8158e-01, 1.0995e-01),
    11: (-1.0, -2.9345e-01, 4.8776e-01, -5.8848e-01, 4.3091e-01, -1.9456e-01, 4.8817e-02, -5.0876e-03),
    12: (-15.441, -2.9703e-01, 1.9512e-01, -8.6705e-02, 2.5594e-02, -4.4986e-03, 4.2279e-04, -1.6477e-05),
    13: (-6.2933, -9.5931e-02, 3.8509e-02, -1.0432e-02, 1.3631e-03, -1.1748e-05, -1.6719e-05, 1.2591e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-2")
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
