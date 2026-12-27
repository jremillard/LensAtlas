"""US11619803B2/example-13: miniature camera lens, 9 elements, 5.94 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.94 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.372, 0.799, (1.5443, 55.9)),  # 1: stop
    (21.538, 0.031, None),
    (4.865, 0.283, (1.6707, 19.2)),
    (3.139, 0.371, None),
    (-36.52, 0.312, (1.6707, 19.2)),  # 5
    (-79.604, 0.206, None),
    (19.817, 0.423, (1.5443, 55.9)),
    (-22.74, 0.036, None),
    (128.932, 0.265, (1.5443, 55.9)),
    (38.34, 0.239, None),  # 10
    (-33.483, 0.66, (1.5443, 55.9)),
    (-87.145, 0.283, None),
    (-2.945, 0.276, (1.6707, 19.2)),
    (-3.196, 0.034, None),
    (4.415, 0.745, (1.5443, 55.9)),  # 15
    (14.547, 0.584, None),
    (-46.045, 0.574, (1.5443, 55.9)),
    (2.965, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.54, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2421, 1.731e-03, 9.044e-04, -2.21e-03, 2.231e-03, -1.291e-03, 3.927e-04, -5.413e-05),
    2: (0.0, -4.075e-02, 5.747e-02, -5.921e-02, 4.376e-02, -2.07e-02, 5.438e-03, -6.018e-04),
    3: (-8.854, -4.059e-02, 2.621e-02, -1.469e-02, 8.722e-03, -4.451e-03, 1.366e-03, -1.649e-04),
    4: (-8.824, 1.944e-02, -3.671e-02, 3.782e-02, -3.125e-02, 1.675e-02, -4.899e-03, 6.3e-04),
    5: (0.0, 1.848e-02, -7.135e-03, -3.576e-03, 2.912e-03, 5.449e-03, -3.972e-03, 6.878e-04),
    6: (0.0, 1.156e-02, -3.329e-03, 4.303e-03, -6.773e-03, 1.213e-02, -4.727e-03, 3.288e-04),
    7: (0.0, -5.041e-02, 3.039e-02, -5.048e-02, 3.748e-02, -1.65e-02, 6.531e-03, -1.456e-03),
    8: (0.0, -1.724e-02, -2.088e-02, -1.683e-02, 1.272e-02, 2.213e-04, -1.452e-03, 9.781e-05),
    9: (0.0, 4.269e-02, -7.706e-02, 2.364e-02, -1.263e-03, 3.782e-04, -5.628e-04, -5.053e-05),
    10: (0.0, 1.93e-02, -4.819e-02, 8.429e-03, 1.086e-03, 1.9e-04, -5.815e-04, 1.594e-04),
    11: (0.0, -3.328e-02, 4.499e-03, -1.375e-02, 1.714e-04, 1.359e-03, 3.851e-04, -1.399e-04),
    12: (0.0, -9.138e-02, 4.247e-02, -1.179e-02, -5.911e-04, 1.414e-03, -3.501e-04, 2.853e-05),
    13: (0.0436, -5.48e-02, 3.4e-02, -9.82e-03, 2.768e-03, -5.126e-04, 4.889e-05, -2.287e-06),
    14: (-2.437, -1.744e-02, 2.376e-03, -2.276e-03, 1.792e-03, -3.557e-04, 1.902e-05, 3.226e-07),
    15: (0.0, -1.364e-02, -1.194e-02, 3.726e-03, -7.391e-04, 5.795e-05, 5.037e-06, -7.767e-07),
    16: (0.0, 9.156e-03, -4.305e-03, 2.435e-04, 7.84e-05, -1.499e-05, 9.941e-07, -2.404e-08),
    17: (0.0, -6.407e-02, 1.745e-02, -1.968e-03, 8.483e-05, 1.573e-06, -2.45e-07, 5.547e-09),
    18: (-9.004, -3.806e-02, 9.927e-03, -1.857e-03, 2.171e-04, -1.523e-05, 5.898e-07, -9.63e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11619803B2/example-13")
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
