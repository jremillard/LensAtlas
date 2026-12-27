"""US10288845B2/embodiment-9: camera lens, 5 elements, 12.01 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12.01 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.088, 2.787, (1.545, 56)),  # 1
    (-13.611, 0.02, None),
    (INF, 0.142, None),  # 3: stop
    (-5.281, 0.388, (1.639, 23.3)),
    (7.901, 0.134, None),  # 5
    (4.784, 0.451, (1.544, 56)),
    (6.363, 0.491, None),
    (-41.154, 0.35, (1.544, 56)),
    (4.194, 0.415, None),
    (3.044, 0.506, (1.66, 20.4)),  # 10
    (6.297, 0.501, None),
    (INF, 0.443, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.19631, -2.108e-03, 1.2796e-03, -7.8379e-04, 2.3389e-04, -4.0508e-05, 3.2449e-06, -9.5691e-08),
    2: (24.276, -4.8908e-02, 1.0424e-01, -8.4639e-02, 3.5185e-02, -8.1139e-03, 9.9552e-04, -5.0952e-05),
    4: (-48.192, -2.3973e-02, 1.1157e-01, -8.5009e-02, 2.3782e-02, -2.1216e-04, -1.0584e-03, 1.4245e-04),
    5: (25.761, 1.4715e-01, -3.8678e-01, 7.5848e-01, -7.649e-01, 4.0631e-01, -1.0981e-01, 1.1993e-02),
    6: (8.5475, 8.1353e-02, -4.4011e-01, 9.5465e-01, -1.0261e+00, 5.7965e-01, -1.6583e-01, 1.899e-02),
    7: (18.668, -5.4431e-02, 5.9959e-02, 1.6415e-01, -3.9746e-01, 3.2123e-01, -1.1418e-01, 1.4912e-02),
    8: (36.503, -2.5223e-01, 7.1721e-01, -9.6372e-01, 6.8611e-01, -2.6629e-01, 5.1417e-02, -3.8397e-03),
    9: (-99.0, -1.8854e-01, 6.4059e-01, -9.6017e-01, 7.9414e-01, -3.7614e-01, 9.4925e-02, -9.904e-03),
    10: (-18.572, -6.8027e-02, 1.8202e-01, -2.406e-01, 1.8266e-01, -7.8682e-02, 1.7836e-02, -1.6583e-03),
    11: (-3.656, -6.7956e-02, 1.0103e-01, -1.2335e-01, 9.3423e-02, -4.038e-02, 9.1829e-03, -8.5745e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-9")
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
