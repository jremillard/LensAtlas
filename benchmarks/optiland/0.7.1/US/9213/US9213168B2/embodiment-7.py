"""US9213168B2/embodiment-7: miniature camera lens, 7 elements, 4.7 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.7 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.552, 0.644, (1.544, 55.9)),  # 1
    (-59.2347, -0.019, None),
    (INF, 0.087, None),  # 3: stop
    (-36.6972, 0.271, (1.65, 21.4)),
    (11.5392, 0.443, None),  # 5
    (-9.4056, 0.326, (1.544, 55.9)),
    (-65.634, 0.074, None),
    (5.5081, 0.488, (1.544, 55.9)),
    (-26.5485, 0.512, None),
    (-1.45584, 0.3, (1.65, 21.4)),  # 10
    (-2.0803, 0.035, None),
    (5.5269, 1.196, (1.544, 55.9)),
    (-1.78164, 0.381, None),
    (-3.7794, 0.45, (1.53, 55.8)),
    (1.86443, 0.7, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.24996, -6.55257e-03, -1.7731e-02, 3.02431e-02, -3.30032e-02, 1.72237e-02, -4.03478e-03),
    2: (-50.0, -5.28204e-02, 7.30552e-02, -4.28443e-02, -2.9421e-03, 1.22346e-02, -3.9352e-03),
    4: (-50.0, -8.7385e-02, 1.14595e-01, -6.87772e-02, 4.82093e-03, 1.37324e-02, -4.15965e-03),
    5: (-50.0, -5.59195e-02, 5.56109e-02, -3.9965e-02, 1.66795e-02, -3.82242e-03, 1.09866e-03),
    6: (-14.728, -4.28602e-02, -1.89061e-02, 6.43553e-03, -4.33981e-03, -5.02596e-05, -4.36603e-09),
    7: (-50.0, -8.75294e-02, 1.9517e-02, -1.44992e-02, 2.16819e-03, 4.6511e-04, -4.14156e-04),
    8: (-50.0, -5.93688e-02, -8.93391e-03, 5.53314e-03, -1.19246e-03, -1.164e-03, 5.27523e-04),
    9: (3.0, -3.06406e-02, -3.18133e-02, 7.75816e-03, 1.04262e-03, -4.08272e-04, -4.7833e-05),
    10: (-2.11829, 1.22411e-01, -1.71303e-01, 9.38898e-02, -4.15955e-02, 1.36852e-02, -1.99216e-03),
    11: (-7.16778, 2.60299e-02, -5.34072e-02, 2.73223e-02, -1.1173e-02, 2.93311e-03, -2.75785e-04),
    12: (2.1305, -5.78245e-02, 2.40501e-02, -7.84867e-03, 5.33907e-04, -1.75044e-05, 1.26961e-05),
    13: (-4.68712, -1.04836e-02, -7.74761e-03, 9.20324e-03, -3.68429e-03, 5.84664e-04, -3.16505e-05),
    14: (-19.2871, -5.71189e-02, 6.98751e-03, -1.87842e-04, 5.07686e-06, 1.9067e-06, -2.77147e-07),
    15: (-7.1832, -2.59797e-02, 4.42064e-03, -5.99594e-04, 5.2545e-05, -2.78886e-06, 6.51816e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9213168B2/embodiment-7")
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
