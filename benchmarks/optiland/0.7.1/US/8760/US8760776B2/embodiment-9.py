"""US8760776B2/embodiment-9: miniature camera lens, 4 elements, 2.68 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.68 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.0979, 0.489, (1.544, 55.9)),
    (-10.3951, 0.061, None),
    (-100.0, 0.246, (1.634, 23.8)),
    (2.15533, 0.419, None),  # 5
    (-1.38855, 0.441, (1.544, 55.9)),
    (-0.6247, 0.029, None),
    (6.9909, 0.435, (1.544, 55.9)),
    (0.80794, 0.3, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.394608, 4.14793e-03, -3.40978e-02, -4.52248e-02, -1.19632e+00, 0.0, 0.0, 0.0),
    3: (10.0, 3.05774e-02, -1.65968e+00, 2.82579e+00, -2.10765e+00, 0.0, 0.0, 0.0),
    4: (10.0, 1.56358e-01, -1.72785e+00, 1.39105e+00, 6.09007e+00, -7.30986e+00, 0.0, 0.0),
    5: (7.51887, 2.56841e-01, -9.83682e-01, 1.46537e+00, 0.0, 0.0, 0.0, 0.0),
    6: (-5.92194, 1.978e-02, -5.59768e-01, 2.40564e+00, -5.42063e+00, 4.14466e+00, 3.1945e+00, -7.48152e+00),
    7: (-3.56023, -2.78827e-01, 3.74186e-01, -1.83543e-01, 4.00056e-01, 1.75407e-01, -8.37997e-01, 3.41791e-01),
    8: (-13.262, -3.0578e-01, 1.9435e-01, -7.18592e-03, -1.17461e-02, -4.58997e-03, 1.61447e-03, 3.06477e-04),
    9: (-9.1754, -2.37814e-01, 1.68099e-01, -1.07037e-01, 3.35974e-02, 3.21565e-04, -3.75036e-03, 8.98165e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-9")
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
