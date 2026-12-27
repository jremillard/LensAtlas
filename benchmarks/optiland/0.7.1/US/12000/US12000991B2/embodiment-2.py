"""US12000991B2/embodiment-2: wide-angle lens, 5 elements, 2.03 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.03 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.3359, 0.464, (1.545, 56.1)),  # 1
    (0.9205, 0.582, None),
    (1.0337, 0.934, (1.566, 37.4)),
    (1.6879, 0.169, None),
    (INF, -0.004, None),  # 5: stop
    (2.2958, 0.779, (1.544, 56)),
    (-1.3907, -0.074, None),
    (INF, 0.329, None),
    (-1.8513, 0.342, (1.686, 18.4)),
    (-186.5672, 0.22, None),  # 10
    (1.0966, 0.973, (1.544, 56)),
    (2.1076, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (4.38744, -3.8375e-02, 4.68228e-02, -2.65321e-02, 8.7328e-03, -1.68106e-03, 1.73205e-04, -7.28001e-06, 0.0, 0.0),
    2: (-0.870104, -1.31077e-01, -1.0751e-01, 5.87996e-01, -9.79622e-01, 8.46022e-01, -4.12791e-01, 1.07666e-01, -1.15585e-02, 0.0),
    3: (-1.92673, 8.65444e-03, -5.58591e-02, -3.21722e-02, -9.39587e-02, 1.50556e-01, -5.05916e-02, 0.0, 0.0, 0.0),
    4: (0.900518, 5.23754e-02, -2.75213e-01, 1.0296e+00, -6.0097e-01, 1.13414e+00, 0.0, 0.0, 0.0, 0.0),
    6: (1.0971, 2.54965e-02, -2.08593e-01, 2.00206e+00, -1.07559e+01, 2.43491e+01, -2.30318e+01, 0.0, 0.0, 0.0),
    7: (1.70912, 7.58979e-02, -1.41306e+00, 8.10496e+00, -2.89154e+01, 5.82244e+01, -6.047e+01, 2.53331e+01, 0.0, 0.0),
    9: (0.0, -6.95299e-02, -2.49451e+00, 2.03599e+01, -1.0156e+02, 2.89692e+02, -4.86124e+02, 4.5442e+02, -2.09322e+02, 3.60265e+01),
    10: (-90.0, -6.11462e-01, 1.54153e+00, -2.79644e+00, 3.02394e+00, -1.87163e+00, 5.72894e-01, -4.92513e-02, 6.7467e-06, -8.45415e-08),
    11: (-8.10931, -6.67122e-02, 8.84939e-02, -6.73973e-02, 3.09979e-02, -8.87858e-03, 1.54134e-03, -1.49804e-04, 0.0, 0.0),
    12: (-1.94408, -1.02752e-01, 4.06628e-02, -1.61675e-03, -6.43926e-03, 3.18047e-03, -7.57903e-04, 1.00862e-04, -7.17712e-06, 2.1291e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12000991B2/embodiment-2")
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
