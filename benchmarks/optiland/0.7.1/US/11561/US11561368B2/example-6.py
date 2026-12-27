"""US11561368B2/example-6: miniature camera lens, 9 elements, 5.75 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.75 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.328, 0.609, (1.5443, 55.9)),  # 1: stop
    (2.369, 0.081, None),
    (2.481, 0.592, (1.5443, 55.9)),
    (1921.433, 0.03, None),
    (10.407, 0.25, (1.6707, 19.2)),  # 5
    (3.771, 0.391, None),
    (13.187, 0.423, (1.5443, 55.9)),
    (20.013, 0.044, None),
    (25.651, 0.318, (1.5443, 55.9)),
    (-19.285, 0.378, None),  # 10
    (-4.337, 0.25, (1.5443, 55.9)),
    (-4.807, 0.086, None),
    (-40.99, 0.565, (1.5443, 55.9)),
    (-120.007, 0.047, None),
    (6.801, 0.651, (1.6707, 19.2)),  # 15
    (5.942, 0.278, None),
    (3.112, 0.841, (1.5443, 55.9)),
    (2.035, 0.35, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.69, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8347, -3.884e-05, 5.664e-03, -8.652e-03, 7.218e-03, -3.548e-03, 8.13e-04, -7.377e-05),
    2: (-2.615, -2.89e-02, -9.346e-03, -6.084e-04, 1.205e-03, -2.335e-04, 6.532e-04, -2.086e-04),
    3: (-0.06428, -4.86e-02, -1.473e-02, 2.544e-03, 4.754e-04, 1.795e-03, -2.918e-04, -5.057e-05),
    4: (0.0, 5.911e-03, -9.98e-03, 1.194e-03, 3.747e-03, -2.067e-03, 2.88e-04, 1.152e-04),
    5: (2.713, 4.915e-03, 6.733e-03, -9.274e-03, 4.527e-03, -3.403e-03, 1.784e-03, -2.91e-04),
    6: (-1.069, -1.793e-04, 1.145e-02, -6.523e-03, -2.411e-04, 1.114e-03, 2.272e-04, -1.532e-04),
    7: (75.52, -2.109e-02, -1.564e-02, 8.717e-03, -4.559e-03, -1.374e-03, 1.487e-03, -3.461e-04),
    8: (0.0, -4.87e-02, -1.406e-02, 1.168e-03, -5.877e-04, 8.182e-04, -1.378e-04, -2.421e-05),
    9: (0.0, -6.455e-02, 2.741e-03, 3.506e-04, 2.403e-03, -3.228e-04, 6.025e-05, -2.732e-05),
    10: (0.0, -4.58e-02, -1.207e-02, 1.804e-02, -7.844e-03, 1.963e-03, -2.325e-04, 2.42e-05),
    11: (0.0, -5.923e-02, 3.398e-03, -5.016e-04, 2.106e-03, -3.218e-04, 8.006e-05, -1.498e-05),
    12: (0.0, -4.012e-02, -1.243e-02, 1.872e-02, -7.872e-03, 1.815e-03, -2.276e-04, 1.733e-05),
    13: (0.0, 4.854e-03, -1.688e-02, 5.84e-03, -2.096e-03, 4.615e-04, -8.135e-05, 3.089e-06),
    14: (0.0, 1.289e-02, -1.22e-02, -1.299e-04, 1.173e-03, -2.669e-04, 2.06e-05, -5.785e-07),
    15: (0.0, 4.745e-03, -2.418e-02, 9.12e-03, -2.017e-03, 2.858e-04, -2.238e-05, 4.17e-07),
    16: (-3.817, -9.592e-03, -1.082e-02, 4.264e-03, -8.287e-04, 9.09e-05, -5.233e-06, 1.107e-07),
    17: (-10.79, -5.336e-02, -3.808e-03, 3.767e-03, -6.168e-04, 4.565e-05, -1.622e-06, 2.252e-08),
    18: (-4.861, -3.762e-02, 6.129e-03, -7.024e-04, 5.364e-05, -2.465e-06, 6.035e-08, -6.326e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11561368B2/example-6")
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
