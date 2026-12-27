"""US10175456B2/embodiment-5: miniature camera lens, 6 elements, 5.23 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.23 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.393, 0.783, (1.544, 55.9)),  # 1
    (35.212, 0.049, None),
    (INF, 0.172, None),  # 3: stop
    (-3.833, 0.21, (1.66, 20.4)),
    (14.458, 0.082, None),  # 5
    (3.346, 0.25, (1.584, 28.2)),
    (3.316, 0.969, None),
    (-107.709, 0.268, (1.639, 23.3)),
    (11.162, 0.298, None),
    (-5.221, 0.255, (1.544, 55.9)),  # 10
    (7.137, 0.05, None),
    (4.016, 0.618, (1.66, 20.4)),
    (13.049, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.507, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.53086, 1.9494e-02, 1.9124e-02, -1.4705e-02, 1.3131e-02, -9.915e-04, 0.0, 0.0),
    2: (-90.0, 9.1857e-02, -1.0094e-01, 5.3492e-02, 2.2665e-02, -2.9512e-02, 0.0, 0.0),
    4: (-25.54, 4.9084e-01, -1.1118e+00, 1.82e+00, -1.6416e+00, 5.6303e-01, 0.0, 0.0),
    5: (-41.532, 5.1046e-01, -1.0183e+00, 1.2812e+00, 8.3516e-01, -1.6746e+00, 0.0, 0.0),
    6: (-78.966, 9.2694e-02, -5.2109e-01, 1.0336e+00, 5.801e-01, -1.2598e+00, 0.0, 0.0),
    7: (-8.7229, -1.453e-01, 3.2259e-01, -4.1866e-01, 8.508e-01, -5.785e-01, 0.0, 0.0),
    8: (90.0, -3.0806e-01, 1.3039e-01, -1.5145e-01, -3.6933e-04, 2.6408e-02, 1.3808e-02, 0.0),
    9: (-37.486, -3.3256e-01, 2.0325e-01, -1.5185e-01, 5.795e-02, -4.3153e-03, 5.0463e-04, 0.0),
    10: (-9.1374, -1.2676e-01, -5.1808e-02, 1.6546e-01, -1.1539e-01, 3.2723e-02, -3.1567e-03, 0.0),
    11: (-75.5, -5.5175e-02, -4.9383e-02, 6.4845e-02, -3.3073e-02, 7.8913e-03, -7.6418e-04, 1.2192e-05),
    12: (-34.12, -4.9475e-02, -3.0151e-03, 1.1448e-02, -4.938e-03, 1.219e-03, -1.8452e-04, 0.0),
    13: (-87.23, -7.7527e-02, 3.2264e-02, -8.9846e-03, 6.9144e-04, 3.8325e-04, -1.0581e-04, 7.7559e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175456B2/embodiment-5")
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
