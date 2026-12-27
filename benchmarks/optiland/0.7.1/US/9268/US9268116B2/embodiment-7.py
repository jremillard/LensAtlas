"""US9268116B2/embodiment-7: miniature camera lens, 6 elements, 3.89 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.89 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.629, 0.532, (1.544, 55.9)),  # 1
    (-284.603, 0.004, None),
    (INF, 0.084, None),  # 3: stop
    (-3.287, 0.24, (1.64, 23.3)),
    (-13.305, 0.124, None),  # 5
    (2.505, 0.23, (1.608, 25.7)),
    (2.017, 0.23, None),
    (48.314, 0.475, (1.544, 55.9)),
    (-4.43, 0.327, None),
    (-2.154, 0.405, (1.544, 55.9)),  # 10
    (-1.081, 0.26, None),
    (-4.585, 0.762, (1.53, 55.8)),
    (1.605, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.375, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.1203, 1.2003e-01, -1.1027e-01, 3.3905e-01, -7.0628e-01, 7.2577e-01, -3.0663e-01),
    2: (-1.0, -2.406e-02, -9.5642e-03, 1.4757e-01, -5.9074e-01, 8.1763e-01, -4.1306e-01),
    4: (-0.39484, 1.3436e-01, -1.0248e-01, 7.8859e-02, -4.2379e-01, 9.1797e-01, -5.97e-01),
    5: (-14.487, 6.285e-02, -6.2185e-02, -1.0307e-01, 6.0874e-02, 2.1129e-01, -2.2504e-01),
    6: (2.6113, -3.3155e-01, 6.1685e-02, -3.4318e-01, 3.6556e-01, -1.2602e-01, 0.0),
    7: (2.0303, -2.2892e-01, -2.8056e-02, 1.787e-02, 2.4326e-02, -2.1296e-02, 3.2777e-03),
    8: (-5.7479, -2.3851e-02, -1.8087e-02, 1.5569e-02, -9.595e-06, 1.3582e-03, 7.3583e-04),
    9: (-30.0, -5.858e-02, -5.3311e-02, -3.2257e-03, 6.0107e-03, 5.5415e-03, 5.2224e-03),
    10: (-0.98667, 1.229e-01, 6.4133e-03, -1.4877e-01, 1.2894e-01, -6.3052e-02, 1.2793e-02),
    11: (-4.0221, -4.9966e-02, 1.6642e-01, -1.1134e-01, 3.199e-02, -4.485e-03, 4.1152e-04),
    12: (-0.43046, -6.0971e-02, -2.4059e-02, 2.7297e-02, -7.462e-03, 8.325e-04, 8.0095e-07),
    13: (-9.6995, -6.1862e-02, 2.1181e-02, -6.8845e-03, 1.4328e-03, -1.8456e-04, 1.0545e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9268116B2/embodiment-7")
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
