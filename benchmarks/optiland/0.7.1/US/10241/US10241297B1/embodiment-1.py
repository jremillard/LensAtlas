"""US10241297B1/embodiment-1: miniature camera lens, 7 elements, 3.902 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.902 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.12, None),  # 1: stop
    (-7.426, 0.22, (1.8211, 24.06)),
    (-9.803, 0.025, None),
    (2.444, 0.511, (1.729, 54.04)),
    (39.415, 0.676, None),  # 5
    (-9.873, 0.21, (1.6713, 19.24)),
    (25.328, 0.158, None),
    (-4.293, 0.315, (1.6509, 21.52)),
    (-3.802, 0.27, None),
    (-2.96, 0.732, (1.5352, 56.09)),  # 10
    (-1.083, 0.035, None),
    (-28.598, 0.561, (1.5352, 56.09)),
    (7.352, 0.045, None),
    (2.324, 0.33, (1.6713, 19.24)),
    (1.124, 0.667, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.2217e-02, 3.6602e-02, -9.2747e-03, -7.4359e-02, 4.905e-02, 1.907e-02, -1.6976e-02),
    3: (0.0, 8.0782e-02, -7.8081e-02, 4.5499e-02, -3.1459e-02, -6.8107e-02, 1.068e-01, -3.8577e-02),
    4: (1.8319, 9.3204e-02, -9.3224e-02, 6.8729e-02, 2.2725e-02, -6.826e-02, 3.1177e-02, 1.6632e-03),
    5: (0.0, -4.6849e-03, 1.1086e-01, -1.2627e-01, 1.6252e-01, 1.2309e-02, -1.9042e-01, 1.1292e-01),
    6: (0.0, -5.7953e-02, 6.9662e-02, -4.6475e-02, 2.0916e-02, 3.2315e-03, -5.4388e-03, 1.5691e-03),
    7: (0.0, 2.2437e-03, 5.3413e-02, -3.1469e-02, -3.9202e-03, 3.0403e-04, -3.6114e-04, -7.0048e-04),
    8: (1.9287, 5.5427e-03, 3.2773e-02, 3.6587e-02, -1.3059e-02, -1.264e-02, -1.7082e-04, 3.2032e-04),
    9: (-4.0483, -6.3446e-02, 5.5667e-02, -8.0428e-03, 1.8395e-02, 4.2887e-03, -5.8742e-03, -3.9697e-05),
    10: (0.75509, 1.0199e-03, 2.4982e-02, 1.9609e-03, -2.5578e-03, -8.5717e-04, 2.3579e-04, 1.1994e-06),
    11: (-3.5427, -2.9332e-02, 3.3861e-02, -6.4173e-03, -3.0301e-04, -1.3596e-04, 4.9408e-06, 8.5115e-07),
    12: (0.0, 3.6113e-03, 6.282e-04, -4.3917e-04, -1.1402e-04, 2.7534e-05, -1.3677e-07, 0.0),
    13: (-15.325, -1.8593e-02, 8.856e-04, 6.0115e-05, -1.3993e-04, 1.3821e-05, 1.9255e-07, 0.0),
    14: (-4.458, -3.9196e-02, 4.3165e-03, -2.0026e-04, 8.5614e-06, 2.1675e-06, -2.476e-07, -1.3452e-08),
    15: (-4.9496, -2.6559e-02, 3.1269e-03, -1.0323e-04, -6.2467e-06, 1.0647e-06, -7.3229e-08, -2.2809e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241297B1/embodiment-1")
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
