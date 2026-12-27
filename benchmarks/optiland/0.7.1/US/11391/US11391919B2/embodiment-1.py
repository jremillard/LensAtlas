"""US11391919B2/embodiment-1: telephoto lens, 6 elements, 14.55 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 14.55 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.009, None),  # 1
    (3.425, 2.06, (1.544, 56)),
    (-27.974, 0.035, None),
    (-24.82, 0.369, (1.584, 28.2)),
    (11.831, 0.375, None),  # 5
    (11.832, 0.301, (1.584, 28.2)),
    (3.79, 0.288, None),
    (INF, 0.144, None),  # 8: stop
    (8.245, 1.722, (1.544, 56)),
    (-26.574, 0.74, None),  # 10
    (-5.755, 0.535, (1.583, 30.2)),
    (6.672, 0.19, None),
    (INF, -0.046, None),
    (5.11, 0.646, (1.669, 19.5)),
    (39.317, 1.0, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.955, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.49221, 1.0965e-03, 1.8545e-04, -3.8904e-05, 1.6298e-05, -4.0112e-06, 5.7654e-07, -3.1903e-08),
    3: (-99.0, 3.3819e-03, -3.4588e-03, 3.4473e-03, -1.5467e-03, 3.8228e-04, -4.9198e-05, 2.5656e-06),
    4: (66.075, 3.661e-02, -2.7742e-02, 1.4708e-02, -4.9258e-03, 1.0206e-03, -1.1895e-04, 6.058e-06),
    5: (20.965, 5.2336e-02, -4.196e-02, 1.7091e-02, -3.8651e-03, 1.9692e-04, 7.5719e-05, -9.4999e-06),
    6: (-81.884, -2.9979e-02, -7.505e-03, 1.0814e-02, -4.1409e-03, 6.7411e-04, -2.3695e-05, -3.3994e-06),
    7: (-6.9431, -4.9448e-02, 1.7378e-02, 1.1742e-03, -1.9155e-03, 6.3811e-04, -7.8807e-05, 0.0),
    9: (-20.797, 1.1323e-02, 9.5474e-04, -5.2218e-04, 4.3682e-04, -5.8929e-05, 0.0, 0.0),
    10: (-99.0, 2.6173e-02, -1.7582e-02, 2.4802e-03, 3.604e-04, -7.7546e-05, 0.0, 0.0),
    11: (-47.943, 1.0111e-02, -7.0098e-02, 3.4168e-02, -1.4441e-02, 5.026e-03, -8.026e-04, 0.0),
    12: (11.116, 3.2327e-02, -8.3259e-02, 4.8703e-02, -1.655e-02, 3.4166e-03, -3.5586e-04, 0.0),
    14: (-20.198, 2.7429e-03, -9.2561e-03, 8.9746e-03, -3.7164e-03, 8.0752e-04, -8.8524e-05, 0.0),
    15: (-88.749, -2.1552e-02, 1.0302e-02, -2.2667e-03, 9.4965e-04, -5.6502e-04, 1.6442e-04, -1.9328e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11391919B2/embodiment-1")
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
