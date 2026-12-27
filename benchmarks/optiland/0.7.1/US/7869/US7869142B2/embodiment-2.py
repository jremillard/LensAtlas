"""US7869142B2/embodiment-2: miniature camera lens, 4 elements, 4.97 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.97 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.166, None),  # 1: stop
    (2.0, 0.76, (1.623, 58.2)),
    (20.4664, 0.139, None),
    (100.0, 0.55, (1.632, 23.4)),
    (3.9779, 0.794, None),  # 5
    (-3.1682, 0.633, (1.53, 55.8)),
    (-3.6044, 0.07, None),
    (2.16543, 1.037, (1.53, 55.8)),
    (2.00139, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.176955, 2.13829e-03, 4.07278e-03, -7.67581e-03, 5.76963e-03, -7.7664e-03),
    3: (0.0, -1.42959e-02, -1.03469e-03, -1.07787e-02, 2.76449e-02, 0.0),
    4: (0.0, -8.4304e-03, -2.20983e-02, 2.10281e-02, 2.39209e-02, 0.0),
    5: (3.89792, 3.32629e-02, -3.23436e-02, 3.88824e-02, -1.57306e-02, 7.42016e-03),
    6: (-40.4977, 3.36439e-02, -4.2883e-02, 2.05715e-02, -5.71321e-03, -1.57644e-03),
    7: (0.275125, -1.02319e-02, 2.00185e-02, -4.97769e-03, -6.68014e-04, 0.0),
    8: (-13.2393, -7.70966e-02, 1.54346e-02, 3.48639e-05, -8.80881e-04, 9.71317e-05),
    9: (-66.5353, -4.78872e-02, 8.9269e-03, -1.67952e-03, 1.56288e-04, -7.12682e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7869142B2/embodiment-2")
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
