"""US12800881B2/embodiment-5: wide-angle lens, 6 elements, 3.36 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.36 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.412, 0.791, (1.594, 26)),  # 1
    (-40.1998, 2.3, None),
    (INF, 0.148, None),  # 3: stop
    (-52.6316, 0.872, (1.526, 56)),
    (-3.7984, 0.05, None),  # 5
    (-7.5311, 0.4, (1.664, 16.3)),
    (21.2404, 0.592, None),
    (8.2984, 2.747, (1.54, 44.8)),
    (6.5774, 0.077, None),
    (3.8435, 2.392, (1.535, 56)),  # 10
    (-2.7233, -1.329, None),
    (INF, 1.379, None),
    (3.04, 1.251, (1.625, 21.8)),
    (1.6204, 2.673, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.055, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.280455, 3.52802e-02, -6.02537e-03, 9.43244e-04, -1.05232e-04, 7.75806e-06, -3.32517e-07, 6.32513e-09),
    2: (90.0, 3.48517e-02, -3.18338e-03, -4.23563e-05, 1.51688e-04, -2.6102e-05, 1.62049e-06, 0.0),
    4: (90.0, -1.30698e-03, -1.91554e-03, 8.3904e-04, -7.3911e-04, 0.0, 0.0, 0.0),
    5: (-2.09211, -1.99615e-02, -1.95147e-03, 3.11402e-03, -2.15777e-03, 3.25147e-04, 0.0, 0.0),
    6: (-17.8037, -3.95631e-02, 5.34366e-03, 1.62538e-03, -1.67222e-03, 3.30579e-04, 0.0, 0.0),
    7: (90.0, -2.77728e-02, 7.97413e-03, -1.52916e-03, 2.25182e-04, -1.92499e-05, 0.0, 0.0),
    8: (1.72469, -1.26752e-02, 1.42924e-03, -4.80185e-05, -1.86855e-06, 1.45251e-07, 0.0, 0.0),
    9: (2.31387, -9.07553e-02, 2.39627e-02, -4.35011e-03, 5.25419e-04, -4.12591e-05, 1.88857e-06, -3.77507e-08),
    10: (-0.758606, -7.49305e-02, 2.03837e-02, -3.41628e-03, 3.74227e-04, -2.63464e-05, 1.06827e-06, -1.8657e-08),
    11: (-0.537799, 2.47791e-02, -4.30052e-03, 6.8749e-04, -6.99364e-05, 4.42991e-06, -1.65358e-07, 3.05393e-09),
    13: (-1.33661, -9.87532e-03, 1.76615e-03, -4.73442e-04, 7.21734e-05, -7.01779e-06, 3.92252e-07, -9.1442e-09),
    14: (-3.2729, 4.19816e-03, -2.7692e-04, -1.87983e-04, 4.16616e-05, -4.21199e-06, 2.18675e-07, -4.70629e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-5")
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
