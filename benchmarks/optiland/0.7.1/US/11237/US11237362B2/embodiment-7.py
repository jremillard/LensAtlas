"""US11237362B2/embodiment-7: wide-angle lens, 4 elements, 0.95 mm, f/2.04. Optiland 0.7.1.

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
    (-1.395, 0.253, (1.545, 56.1)),  # 1
    (2.955, 0.168, None),
    (INF, 0.112, None),  # 3: stop
    (-3.351, 0.809, (1.544, 56)),
    (-1.057, -0.203, None),  # 5
    (INF, 0.233, None),
    (1.224, 0.99, (1.544, 56)),
    (-0.408, 0.075, None),
    (-0.291, 0.441, (1.669, 19.4)),
    (-0.648, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-73.258, 8.8403e-01, 4.7153e+00, -4.9595e+01, 2.2657e+02, -5.517e+02, 6.9765e+02, -3.6117e+02, 0.0, 0.0),
    2: (0.0, 4.4739e+00, 1.7968e+01, -5.7581e+02, 8.0448e+03, -6.2731e+04, 3.8961e+05, -1.1506e+06, 0.0, 0.0),
    4: (0.0, 9.1663e-01, 2.6656e+00, -1.3068e+01, -2.1192e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.1295e+00, 1.026e+01, -5.1203e+01, 1.4509e+02, -2.1583e+02, 1.2868e+02, 0.0, 0.0, 0.0),
    7: (-20.176, 1.6627e-01, 3.6505e+00, -2.6797e+01, 9.8058e+01, -2.1525e+02, 2.784e+02, -1.913e+02, 5.2157e+01, 0.0),
    8: (-4.6797, -2.0211e+00, 1.604e+01, -7.3484e+01, 1.8966e+02, -2.7274e+02, 1.9694e+02, -4.3262e+01, -1.1814e+01, 0.0),
    9: (-2.3712, -1.9775e-01, 6.6611e+00, -3.4205e+01, 6.3784e+01, 3.1014e+01, -3.2797e+02, 5.5774e+02, -4.1361e+02, 1.1716e+02),
    10: (-0.92305, 1.1977e+00, 8.851e-02, -3.0662e+00, 5.9913e+00, -8.8102e+00, 2.4985e+01, -5.2214e+01, 4.9957e+01, -1.7442e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-7")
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
