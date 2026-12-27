"""US9448385B2/embodiment-5: miniature camera lens, 6 elements, 4.11 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.11 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.349, None),  # 1: stop
    (1.469, 0.577, (1.544, 55.9)),
    (9.252, 0.028, None),
    (INF, 0.03, None),
    (-14.129, 0.24, (1.64, 23.3)),  # 5
    (6.786, 0.348, None),
    (10.104, 0.349, (1.64, 23.3)),
    (14.808, 0.47, None),
    (-2.483, 0.471, (1.544, 55.9)),
    (-1.626, 0.056, None),  # 10
    (1.971, 0.3, (1.64, 23.3)),
    (1.658, 0.518, None),
    (5.605, 0.4, (1.544, 55.9)),
    (1.863, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),  # 15
    (INF, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18148, -1.5552e-02, 6.883e-02, -2.1397e-01, 2.8715e-01, -1.6495e-01, 0.0, 0.0),
    3: (12.867, -1.0704e-01, 1.0362e-02, 3.594e-01, -6.9572e-01, 5.2375e-01, -1.5437e-01, 0.0),
    5: (-90.0, -1.0612e-01, 1.8141e-01, 2.3677e-01, -7.9521e-01, 7.7702e-01, -2.3796e-01, 0.0),
    6: (-25.675, -1.9819e-02, 2.1235e-01, -1.6148e-01, 3.2473e-02, -1.4009e-02, 1.0642e-01, 0.0),
    7: (-89.994, -1.6385e-01, 1.3267e-01, -9.3131e-01, 2.5726e+00, -4.0399e+00, 3.2486e+00, -9.9216e-01),
    8: (-16.435, -1.2545e-01, 1.665e-01, -6.9014e-01, 1.3326e+00, -1.4304e+00, 8.1326e-01, -1.7643e-01),
    9: (-2.7374, 5.2244e-02, -1.9742e-02, -1.4118e-02, 1.2518e-02, -2.179e-03, 0.0, 0.0),
    10: (-1.8467, -9.0721e-03, 4.8002e-02, -7.8975e-02, 9.4245e-02, -5.1702e-02, 1.2639e-02, -1.1375e-03),
    11: (-7.3605, -9.743e-02, 2.3597e-02, -1.6046e-02, 3.7155e-03, -2.5343e-04, 0.0, 0.0),
    12: (-7.2304, -9.0611e-02, 2.2509e-02, -6.0443e-03, -1.0453e-03, 1.2475e-03, -2.8291e-04, 2.0154e-05),
    13: (-90.0, -2.9819e-01, 1.3112e-01, -1.5472e-02, -4.5029e-03, 1.7984e-03, -2.3574e-04, 1.0823e-05),
    14: (-10.459, -1.8506e-01, 9.7934e-02, -3.8677e-02, 1.1406e-02, -2.2323e-03, 2.4604e-04, -1.1382e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-5")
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
