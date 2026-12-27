"""US9170400B2/embodiment-7: miniature camera lens, 6 elements, 4.84 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.84 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (2.741, 0.618, (1.547, 53.6)),
    (7.97, 0.619, None),
    (-31.686, 0.431, (1.632, 23.4)),
    (4.949, 0.104, None),  # 5
    (4.974, 0.909, (1.535, 56.3)),
    (14.759, 0.271, None),
    (10.936, 0.901, (1.544, 55.9)),
    (-1.395, 0.215, None),
    (-1.268, 0.77, (1.535, 56.3)),  # 10
    (-1.105, 0.121, None),
    (9.406, 0.45, (1.544, 55.9)),
    (0.988, 0.8, None),
    (INF, 0.37, (1.517, 64.2)),
    (INF, 0.659, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.1894, -4.183e-03, 1.1674e-03, -2.6291e-03, 2.3174e-05, 9.6426e-04, -6.3898e-04),
    3: (-1.0, -4.3502e-03, -1.1656e-03, -2.6377e-03, -1.1748e-03, 1.1787e-03, -8.7615e-04),
    4: (-2.8241, -5.3486e-02, -9.9723e-04, -4.5181e-03, 1.1027e-03, 1.6486e-04, -9.1477e-04),
    5: (-18.557, -1.9885e-02, -1.1456e-03, 1.6439e-03, -3.9212e-04, -1.3484e-04, 4.8149e-05),
    6: (-20.0, 5.9208e-03, -1.8172e-03, 5.9219e-04, -3.413e-04, 5.774e-05, -3.1551e-06),
    7: (-20.0, -2.0869e-02, -1.4477e-03, -4.4271e-05, -7.0326e-05, 1.1669e-05, 0.0),
    8: (3.0, -1.0764e-02, -5.669e-04, -1.0202e-03, 4.7387e-04, -5.8894e-05, 9.0138e-07),
    9: (-3.2142, 8.7832e-03, 2.2083e-03, 1.5323e-04, -2.0517e-05, -1.0967e-05, 0.0),
    10: (-3.5823, 2.5685e-02, 7.1069e-04, -9.5757e-04, 4.4542e-05, 1.0023e-05, -1.5157e-06),
    11: (-4.9767, -1.5327e-02, 3.8435e-03, -1.1227e-03, 1.5192e-04, -9.523e-07, -4.688e-07),
    12: (-1.0, -5.9943e-02, 8.5393e-04, 8.5283e-04, -3.5958e-05, -4.3277e-06, 3.2689e-07),
    13: (-4.6903, -2.6396e-02, 3.6658e-03, -3.3633e-04, 1.506e-05, -2.8632e-07, 8.3539e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9170400B2/embodiment-7")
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
