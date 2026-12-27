"""US10838173B2/embodiment-4: miniature camera lens, 7 elements, 3.99 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.99 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.416, None),  # 1: stop
    (1.786, 0.631, (1.545, 56)),
    (26.276, 0.05, None),
    (10.814, 0.24, (1.639, 23.5)),
    (3.375, 0.296, None),  # 5
    (4.334, 0.26, (1.66, 20.4)),
    (3.206, 0.054, None),
    (INF, 0.044, None),
    (8.485, 0.566, (1.544, 56)),
    (-3.564, 0.229, None),  # 10
    (-1.135, 0.32, (1.576, 30.8)),
    (-1.82, 0.035, None),
    (1.8, 0.485, (1.569, 39.3)),
    (5.355, 0.425, None),
    (122.166, 0.34, (1.53, 46.7)),  # 15
    (1.972, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.26591, 2.9567e-03, 8.8745e-03, -1.6682e-02, 1.7846e-02, -8.5366e-03, 0.0, 0.0),
    3: (-90.0, -5.2167e-02, 1.138e-01, -1.2717e-01, 6.4349e-02, -1.256e-02, 0.0, 0.0),
    4: (-64.466, -8.9699e-02, 1.8913e-01, -2.2322e-01, 1.3138e-01, -2.6985e-02, 0.0, 0.0),
    5: (-6.609, -6.4482e-02, 1.2435e-01, -2.1096e-01, 1.5943e-01, -5.0198e-02, 0.0, 0.0),
    6: (-55.971, -8.1028e-02, 1.0467e-03, -1.4697e-01, 1.1643e-01, -2.8405e-02, 0.0, 0.0),
    7: (-18.386, -1.3381e-01, 2.196e-01, -6.3599e-01, 9.0131e-01, -5.9417e-01, 1.4817e-01, 0.0),
    9: (28.625, -1.3417e-01, 1.9118e-01, -5.0695e-01, 8.1802e-01, -5.7692e-01, 1.421e-01, 0.0),
    10: (-71.11, -1.7719e-01, 2.2246e-01, -3.2705e-01, 3.5118e-01, -1.7555e-01, 1.2374e-02, 8.688e-03),
    11: (-7.1158, 1.8688e-02, -7.9376e-02, 1.5406e-01, -1.2072e-01, 4.4355e-02, -1.2442e-02, 0.0),
    12: (-13.323, -1.1615e-01, 8.3932e-02, 1.5727e-02, -3.75e-02, 1.4389e-02, -1.6963e-03, 0.0),
    13: (-11.249, -7.0045e-03, -1.138e-01, 6.9597e-02, -6.2686e-05, -2.2126e-02, 9.5411e-03, -1.2031e-03),
    14: (-41.32, 1.1758e-01, -2.7359e-01, 2.1219e-01, -9.681e-02, 2.5818e-02, -3.5989e-03, 1.983e-04),
    15: (90.0, -1.5458e-01, -4.4241e-02, 6.526e-02, -2.19e-02, 3.4991e-03, -2.8389e-04, 9.7932e-06),
    16: (-0.67717, -2.3409e-01, 8.9372e-02, -2.204e-02, 3.4649e-03, -3.541e-04, 1.9517e-05, -2.6592e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-4")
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
