"""US8941933B2/embodiment-2: miniature camera lens, 4 elements, 1.48 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.48 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (0.597, 0.283, (1.544, 55.9)),
    (3.534, 0.171, None),
    (-1.159, 0.19, (1.64, 23.3)),
    (5.466, 0.062, None),  # 5
    (3.917, 0.239, (1.535, 55.7)),
    (-0.666, 0.025, None),
    (0.942, 0.226, (1.535, 55.7)),
    (0.401, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.34256, -3.8114e-01, -2.2388e+00, 4.682e+01, -4.5015e+02, 0.0, 0.0, 0.0),
    3: (90.0, -6.3349e-01, -2.1567e+01, 2.7841e+02, -1.8784e+03, 0.0, 0.0, 0.0),
    4: (-90.0, -1.2924e+01, 2.0911e+02, -2.7391e+03, 2.1348e+04, -7.1686e+04, 0.0, 0.0),
    5: (-90.0, -5.976e+00, 3.397e+01, -1.7623e+02, 1.0544e+03, -2.072e+03, 0.0, 0.0),
    6: (-5.838, 3.1378e+00, -1.1159e+02, 1.8257e+03, -1.8688e+04, 1.1079e+05, -3.5079e+05, 4.5668e+05),
    7: (-9.9597, -1.8084e-01, 2.8146e+01, -1.8994e+02, 5.2156e+02, -6.9132e+02, 4.1833e+02, -9.2117e+01),
    8: (-0.96381, -6.6654e+00, 3.4975e+01, -8.1216e+01, 4.4393e+01, 1.0699e+02, -1.2785e+02, 8.2709e+00),
    9: (-5.2976, -3.3552e+00, 1.5657e+01, -5.3915e+01, 1.285e+02, -1.9526e+02, 1.6196e+02, -5.3997e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8941933B2/embodiment-2")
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
