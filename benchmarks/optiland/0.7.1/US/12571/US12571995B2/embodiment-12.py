"""US12571995B2/embodiment-12: miniature camera lens, 4 elements, 8.64 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.64 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.074, None),  # 1: stop
    (2.5365, 1.982, (1.545, 56.1)),
    (-7.4508, 0.182, None),
    (7.7304, 0.313, (1.614, 25.6)),
    (1.9574, 1.07, None),  # 5
    (INF, 0.1, (1.517, 64.2)),
    (INF, 1.088, None),
    (INF, 0.466, None),
    (-7.7179, 0.558, (1.686, 18.4)),
    (-5.0896, 0.029, None),  # 10
    (-5.4036, 0.569, (1.544, 56)),
    (-55.0839, 0.492, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.934, None),
]

ASPHERES = {  # surface: K, A1, A2, ... A20
    1: (0.0, -1.005186e-01, -9.077455e-03, 1.951568e-03, -9.74232e-04, 3.410428e-04, 1.374276e-03, -3.634441e-04, 2.777344e-05, -5.130121e-05, 2.17413e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-4.571607, 0.0, 0.0, 0.0, 3.39653681e-02, 0.0, -6.19221093e-03, 0.0, 1.55558148e-03, 0.0, -2.14528631e-04, 0.0, 1.38491676e-05, 0.0, 3.23982577e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-18.45429, 0.0, 0.0, 0.0, 7.25195018e-04, 0.0, 6.90627133e-03, 0.0, -3.77745226e-03, 0.0, 1.0013312e-03, 0.0, -1.27580327e-04, 0.0, 5.97308578e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (5.480658, 0.0, 0.0, 0.0, -1.05521135e-01, 0.0, 8.21520701e-02, 0.0, -4.12732867e-02, 0.0, 1.27198123e-02, 0.0, -2.13320931e-03, 0.0, 1.46312273e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-6.474913, 0.0, 0.0, 0.0, -1.8815e-02, 0.0, 3.07096865e-02, 0.0, -3.43550553e-03, 0.0, -6.74062362e-03, 0.0, 4.10517055e-03, 0.0, -6.19568271e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-8.281599, 0.0, 0.0, 0.0, -6.27554935e-02, 0.0, 7.74768024e-02, 0.0, -2.53326317e-01, 0.0, 4.2869112e-01, 0.0, -4.54500888e-01, 0.0, 2.9923688e-01, 0.0, -1.17292023e-01, 0.0, 2.44581218e-02, 0.0, -2.00006336e-03),
    10: (-12.97406, 0.0, 0.0, 0.0, -1.98398982e-01, 0.0, 5.64597814e-01, 0.0, -1.15872239e+00, 0.0, 1.43859549e+00, 0.0, -1.12970087e+00, 0.0, 5.62759798e-01, 0.0, -1.71678548e-01, 0.0, 2.90549459e-02, 0.0, -2.06972546e-03),
    11: (8.838421, 0.0, 0.0, 0.0, -2.20480217e-01, 0.0, 7.07532291e-01, 0.0, -1.39976068e+00, 0.0, 1.70799165e+00, 0.0, -1.3217627e+00, 0.0, 6.50325966e-01, 0.0, -1.96621636e-01, 0.0, 3.31587013e-02, 0.0, -2.37328502e-03),
    12: (98.99919, 0.0, 0.0, 0.0, -4.53396228e-02, 0.0, 2.47517412e-02, 0.0, -2.57663565e-02, 0.0, 2.0024868e-02, 0.0, -1.04153732e-02, 0.0, 3.37121328e-03, 0.0, -6.35085125e-04, 0.0, 5.9735321e-05, 0.0, -1.80360874e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 9, 4: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12571995B2/embodiment-12")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^1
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
