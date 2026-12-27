"""US11262545B2/embodiment-7: telephoto lens, 6 elements, 16.57 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 16.57 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.69, None),  # 1
    (3.912, 2.1, (1.544, 56)),
    (-45.677, 0.168, None),
    (7.925, 0.356, (1.693, 33.7)),
    (2.539, 0.349, None),  # 5
    (INF, -0.243, None),  # 6: stop
    (6.292, 0.713, (1.587, 59.5)),
    (-7.129, 0.208, None),
    (-4.845, 1.377, (1.723, 29.2)),
    (4.76, 0.076, None),  # 10
    (8.004, 0.549, (2.002, 20.7)),
    (-25.6, 0.282, None),
    (3.363, 0.366, (1.756, 45.6)),
    (3.392, 0.64, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 8.852, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.99825, -2.8156e-04, 1.0381e-04, 6.202e-06, -6.0094e-06, 1.5015e-06, -2.584e-07, 2.0849e-08),
    3: (10.0, 2.3455e-02, -9.1608e-04, 9.9126e-04, -4.8367e-04, 8.2367e-05, -1.095e-07, -2.8326e-06),
    4: (14.88, -4.1065e-02, 1.85e-02, -7.6847e-03, 1.6495e-03, -1.7495e-04, -5.6231e-06, 1.2765e-06),
    5: (0.64121, -6.8362e-02, 2.8664e-02, -1.2873e-02, 3.2506e-03, -5.5918e-04, 1.9346e-05, 1.3355e-05),
    7: (0.0, 1.1764e-02, 3.954e-03, -1.0016e-03, 3.0057e-05, -1.4842e-04, -2.1199e-06, 8.1071e-06),
    8: (0.0, 5.9022e-03, -8.1938e-03, 4.3297e-03, -5.5664e-04, -2.0603e-04, 2.1728e-05, 4.2534e-06),
    9: (0.0, -3.2802e-03, 2.6602e-03, -4.271e-04, 5.195e-04, 3.8739e-05, -1.0953e-04, 2.5387e-05),
    10: (0.0, -3.8102e-03, -1.6165e-03, 3.318e-03, -3.2859e-04, -1.6992e-04, -7.4283e-05, 2.946e-05),
    11: (11.819, 4.5519e-02, -5.0263e-02, 3.9705e-02, -1.5543e-02, 2.6047e-03, -1.1451e-04, -3.039e-06),
    12: (-1.0, 5.2152e-02, -6.9758e-02, 6.2372e-02, -2.6634e-02, 4.8579e-03, -2.097e-04, -1.0827e-05),
    13: (-14.4, 4.0392e-03, -7.8642e-02, 6.8548e-02, -2.8434e-02, 4.6287e-03, 5.1402e-06, -3.9505e-05),
    14: (-7.4707, -3.5686e-02, -1.5809e-02, 1.6446e-02, -3.9222e-03, -1.8231e-03, 1.0701e-03, -1.4779e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-7")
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
