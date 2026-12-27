"""US9366845B2/embodiment-3: miniature camera lens, 7 elements, 3.65 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.315, None),  # 1: stop
    (1.629, 0.5, (1.544, 55.9)),
    (13.484, 0.077, None),
    (3.326, 0.271, (1.65, 21.4)),
    (1.914, 0.27, None),  # 5
    (6.139, 0.393, (1.544, 55.9)),
    (30.926, 0.157, None),
    (-9.731, 0.23, (1.65, 21.4)),
    (15.504, 0.06, None),
    (8.375, 0.42, (1.544, 55.9)),  # 10
    (-15.944, 0.149, None),
    (2.897, 0.499, (1.544, 55.9)),
    (4.161, 0.211, None),
    (2.529, 0.552, (1.544, 55.9)),
    (1.36, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.139, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.20179, -1.6154e-03, -1.2454e-02, 4.1966e-02, -6.3923e-02, 5.5731e-02, -1.4862e-02, 0.0),
    3: (40.042, -1.2601e-01, 3.5287e-01, -4.7518e-01, 3.933e-01, -1.7583e-01, 3.0628e-02, 0.0),
    4: (-36.055, -1.3594e-01, 4.1483e-01, -5.2444e-01, 3.8071e-01, -1.5383e-01, 1.2377e-02, 0.0),
    5: (-19.011, 1.2763e-01, -2.0795e-01, 4.9453e-01, -5.748e-01, 3.2571e-01, -7.7776e-02, 0.0),
    6: (-50.0, -7.1145e-02, -5.6667e-03, 2.2018e-02, -2.9138e-02, 5.7097e-02, -4.6188e-02, 0.0),
    7: (-28.582, -4.083e-02, -6.9467e-02, 9.0966e-03, -2.487e-02, 2.434e-03, -5.8876e-12, 0.0),
    8: (78.411, -1.3039e-02, -1.2086e-02, -4.7147e-02, 6.074e-03, 7.6223e-03, 1.1523e-11, 0.0),
    9: (-33.333, -1.3719e-01, 1.3287e-01, -1.0724e-01, -1.2058e-01, 3.0729e-01, -2.0217e-01, 4.5152e-02),
    10: (-90.0, -1.3756e-01, 2.4907e-01, -4.2735e-01, 3.9917e-01, -1.701e-01, 2.4518e-02, 0.0),
    11: (73.877, -1.8656e-01, 2.6422e-01, -2.9683e-01, 2.195e-01, -8.092e-02, 1.0993e-02, 0.0),
    12: (-27.405, -6.7523e-02, 3.6482e-02, -8.0399e-02, 5.087e-02, -1.8186e-02, 3.0474e-03, 0.0),
    13: (-68.048, -2.549e-02, 1.2104e-02, -2.5924e-02, 1.1109e-02, -1.722e-03, 8.6956e-05, 0.0),
    14: (-0.87458, -3.8149e-01, 1.9095e-01, -5.8415e-02, 1.3524e-02, -2.2742e-03, 2.3093e-04, -1.024e-05),
    15: (-1.4766, -2.7976e-01, 1.6707e-01, -7.5493e-02, 2.2766e-02, -4.1806e-03, 4.1462e-04, -1.689e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-3")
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
