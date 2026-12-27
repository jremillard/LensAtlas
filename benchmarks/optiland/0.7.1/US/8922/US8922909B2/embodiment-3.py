"""US8922909B2/embodiment-3: miniature camera lens, 5 elements, 3.72 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.72 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.773, 0.561, (1.544, 55.9)),  # 1
    (19.077, 0.026, None),
    (INF, 0.039, None),  # 3: stop
    (2.004, 0.24, (1.64, 23.3)),
    (1.299, 0.362, None),  # 5
    (-27.186, 0.444, (1.544, 55.9)),
    (-2.506, 0.448, None),
    (-0.609, 0.3, (1.64, 23.3)),
    (-1.031, 0.03, None),
    (1.333, 1.195, (1.535, 55.7)),  # 10
    (2.523, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.74089, -9.7144e-03, 6.0601e-03, -2.6776e-02, -5.7273e-02, 2.0966e-01, -2.2964e-01, 7.1422e-02),
    2: (0.0, -4.0634e-02, 8.0257e-02, -2.5643e-02, -1.8898e-01, 1.7287e-01, -9.666e-02, 7.0652e-02),
    4: (-14.645, 2.4701e-02, -6.9002e-02, -5.3423e-03, 7.5517e-02, -1.0039e-01, -2.2328e-01, 2.6241e-01),
    5: (-4.5241, 7.1973e-02, 2.141e-02, -4.016e-01, 1.5419e+00, -2.9198e+00, 2.7105e+00, -9.8661e-01),
    6: (-10.486, -4.0175e-02, -1.2917e-02, 5.7505e-02, -3.1388e-02, -1.5407e-01, 3.9953e-01, -2.064e-01),
    7: (3.1869, 1.0018e-02, -1.4325e-01, 4.4378e-01, -6.9808e-01, 6.0487e-01, -2.3358e-01, 4.3455e-02),
    8: (-3.6037, -2.8387e-01, 2.8247e-01, -3.5626e-02, -4.176e-02, 6.113e-03, 2.2746e-02, -1.2156e-02),
    9: (-0.72059, 7.5879e-02, 7.895e-03, 3.7322e-02, -7.15e-04, -4.5614e-03, -1.5942e-03, 6.02e-04),
    10: (-15.56, -1.0345e-01, 5.6197e-02, -3.0877e-02, 1.0422e-02, -1.6199e-03, 7.7794e-05, 2.3766e-06),
    11: (-10.263, -5.2325e-02, 1.395e-02, -4.2635e-03, 5.5549e-04, 9.5805e-06, -1.1168e-05, 9.1396e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-3")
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
