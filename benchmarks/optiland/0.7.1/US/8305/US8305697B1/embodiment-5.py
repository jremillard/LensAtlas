"""US8305697B1/embodiment-5: miniature camera lens, 5 elements, 3.83 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.83 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.63876, 0.542, (1.535, 56.3)),  # 1
    (-14.3155, 0.03, None),
    (INF, 0.095, None),  # 3: stop
    (9.418, 0.26, (1.65, 21.4)),
    (2.49188, 0.417, None),  # 5
    (-6.9747, 0.571, (1.614, 25.6)),
    (12.7462, 0.127, None),
    (-5.6159, 0.794, (1.535, 56.3)),
    (-0.84433, 0.315, None),
    (-8.3293, 0.32, (1.535, 56.3)),  # 10
    (1.33367, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.495, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.0872, 1.61907e-01, -1.37289e-01, 1.08941e-01, -8.98894e-02, 1.10316e-02, -1.48108e-02),
    2: (-50.0, -2.10926e-03, 6.29557e-03, -1.04746e-01, 1.08954e-01, -1.75572e-01, 1.3989e-01),
    4: (-20.2789, 2.2278e-02, 6.00484e-02, 1.85307e-02, -2.35782e-01, 2.9689e-01, -1.08148e-01),
    5: (-1.99658, 1.27072e-02, 1.43442e-01, -1.91021e-01, 3.64091e-01, -4.43251e-01, 2.52243e-01),
    6: (-35.0938, -1.90845e-01, -3.88125e-02, 1.03393e-01, -3.18922e-02, -1.32735e-02, 0.0),
    7: (1.0, -1.1362e-01, -3.68064e-02, 7.17456e-02, -4.13838e-02, 1.03709e-02, 0.0),
    8: (14.0117, -5.0889e-02, 1.38031e-01, -1.60085e-01, 1.3367e-01, -6.47694e-02, 1.28206e-02),
    9: (-3.04685, -1.1235e-01, 1.39078e-01, -6.90648e-02, 2.92272e-02, -1.08663e-02, 1.77785e-03),
    10: (1.0, 9.03998e-02, -5.07923e-02, 1.01822e-02, -4.51417e-04, -9.07255e-05, 8.87198e-06),
    11: (-9.82505, -1.83921e-02, 5.21109e-03, -3.78711e-03, 8.89284e-04, -9.4007e-05, 4.11428e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8305697B1/embodiment-5")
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
