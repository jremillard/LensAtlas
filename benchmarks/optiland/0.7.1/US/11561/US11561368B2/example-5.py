"""US11561368B2/example-5: miniature camera lens, 9 elements, 5.74 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.74 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.354, 0.605, (1.5443, 55.9)),  # 1: stop
    (2.389, 0.08, None),
    (2.5, 0.592, (1.5443, 55.9)),
    (-234.603, 0.033, None),
    (9.894, 0.25, (1.6707, 19.2)),  # 5
    (3.703, 0.398, None),
    (13.327, 0.419, (1.5443, 55.9)),
    (18.439, 0.037, None),
    (27.537, 0.335, (1.5443, 55.9)),
    (-21.397, 0.385, None),  # 10
    (-4.351, 0.25, (1.5443, 55.9)),
    (-4.824, 0.054, None),
    (-51.211, 0.609, (1.5443, 55.9)),
    (-803.232, 0.03, None),
    (5.75, 0.624, (1.6707, 9.21)),  # 15
    (6.009, 0.324, None),
    (3.282, 0.84, (1.5443, 55.9)),
    (2.029, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.693, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8398, -7.158e-05, 5.555e-03, -8.655e-03, 7.22e-03, -3.548e-03, 8.128e-04, -7.404e-05),
    2: (-2.613, -2.891e-02, -9.371e-03, -6.233e-04, 1.204e-03, -2.321e-04, 6.534e-04, -2.093e-04),
    3: (-0.05964, -4.855e-02, -1.468e-02, 2.547e-03, 4.614e-04, 1.786e-03, -2.94e-04, -4.879e-05),
    4: (0.0, 5.628e-03, -1.001e-02, 1.151e-03, 3.758e-03, -2.056e-03, 2.872e-04, 1.084e-04),
    5: (2.12, 4.86e-03, 6.573e-03, -9.245e-03, 4.529e-03, -3.41e-03, 1.781e-03, -2.912e-04),
    6: (-1.115, -2.806e-04, 1.158e-02, -6.68e-03, -3.003e-04, 1.113e-03, 2.339e-04, -1.525e-04),
    7: (77.61, -2.01e-02, -1.572e-02, 8.868e-03, -4.517e-03, -1.378e-03, 1.48e-03, -3.46e-04),
    8: (0.0, -4.78e-02, -1.39e-02, 1.063e-03, -5.647e-04, 8.489e-04, -1.281e-04, -2.677e-05),
    9: (0.0, -6.42e-02, 2.774e-03, 4.305e-04, 2.414e-03, -3.244e-04, 6.011e-05, -2.64e-05),
    10: (0.0, -4.575e-02, -1.189e-02, 1.803e-02, -7.84e-03, 1.967e-03, -2.317e-04, 2.402e-05),
    11: (0.0, -5.865e-02, 3.382e-03, -4.948e-04, 2.1e-03, -3.253e-04, 7.911e-05, -1.509e-05),
    12: (0.0, -3.996e-02, -1.243e-02, 1.869e-02, -7.878e-03, 1.813e-03, -2.284e-04, 1.708e-05),
    13: (0.0, 6.28e-03, -1.7e-02, 5.8875e-03, -2.09e-03, 4.621e-04, -8.069e-05, 3.642e-06),
    14: (0.0, 1.116e-02, -1.232e-02, -9.41e-05, 1.179e-03, -2.665e-04, 2.065e-05, -5.614e-07),
    15: (0.0, 2.731e-03, -2.411e-02, 9.102e-03, -2.018e-03, 2.8625e-04, -2.227e-05, 4.384e-07),
    16: (-1.921, -9.36e-03, -1.098e-02, 4.264e-03, -8.284e-04, 9.091e-05, -5.235e-06, 1.103e-07),
    17: (-14.04, -5.313e-02, -3.791e-03, 3.766e-03, -6.168e-04, 4.566e-05, -1.622e-06, 2.241e-08),
    18: (-5.164, -3.692e-02, 6.061e-03, -6.995e-04, 5.366e-05, -2.469e-06, 6.022e-08, -6.225e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-5")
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
