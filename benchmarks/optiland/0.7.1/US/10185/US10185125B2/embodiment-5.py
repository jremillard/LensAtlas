"""US10185125B2/embodiment-5: miniature camera lens, 5 elements, 3.17 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.17 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.483, 0.46, (1.545, 56.1)),  # 1
    (3.764, 0.096, None),
    (INF, 0.274, None),  # 3: stop
    (-11.588, 0.397, (1.544, 56)),
    (-2.465, -0.24, None),  # 5
    (INF, 0.27, None),
    (-9.905, 0.293, (1.66, 20.4)),
    (5.917, 0.365, None),
    (-2.276, 0.791, (1.584, 28.2)),
    (-0.764, 0.03, None),  # 10
    (6.386, 0.584, (1.639, 23.3)),
    (0.864, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.77244, -5.1489e-02, 1.2149e-01, -3.8733e-01, 4.8395e-01, -3.1269e-01, 5.8382e-03, 0.0),
    2: (-0.47933, 9.8867e-03, -1.5305e-01, 4.8228e-01, -1.0802e+00, 9.0862e-01, -2.7325e-01, 0.0),
    4: (46.478, -2.5116e-02, -2.4175e-01, 7.5496e-01, -2.3321e+00, 3.1531e+00, -1.764e+00, 0.0),
    5: (0.35419, -4.7686e-01, 1.6967e+00, -4.2305e+00, 4.9062e+00, -2.2998e+00, 3.0602e-02, 0.0),
    7: (49.338, -7.0693e-01, 1.7088e+00, -3.5443e+00, 3.1405e+00, -4.3953e-01, -7.073e-01, 0.0),
    8: (-23.563, -3.1629e-01, 4.2728e-01, -6.6815e-01, 6.5772e-01, -4.1018e-01, 1.2728e-01, 0.0),
    9: (-3.1097, -1.026e-01, 8.1848e-02, -6.4602e-01, 1.3694e+00, -1.3783e+00, 6.9435e-01, -1.3623e-01),
    10: (-3.3128, -1.7622e-01, 1.6808e-02, 7.9877e-02, -1.845e-01, 1.9612e-01, -8.5297e-02, 1.2992e-02),
    11: (-90.0, -7.376e-02, -8.8799e-02, 1.4125e-01, -8.1786e-02, 2.3735e-02, -3.432e-03, 1.9722e-04),
    12: (-6.0053, -9.0485e-02, 3.6498e-02, -1.0792e-02, 2.3434e-03, -3.9193e-04, 4.0349e-05, -1.7282e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-5")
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
