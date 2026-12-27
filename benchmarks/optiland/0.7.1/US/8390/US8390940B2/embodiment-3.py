"""US8390940B2/embodiment-3: miniature camera lens, 6 elements, 3.36 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.36 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (1.86242, 0.613, (1.544, 55.9)),
    (-4.6954, 0.077, None),
    (107.4095, 0.235, (1.634, 23.8)),
    (2.8089, 0.148, None),  # 5
    (-9.209, 0.33, (1.544, 55.9)),
    (-13.7149, 0.115, None),
    (7.8157, 0.235, (1.544, 55.9)),
    (5.72, 0.169, None),
    (-4.8994, 0.389, (1.544, 55.9)),  # 10
    (-0.77925, 0.099, None),
    (-170.722, 0.467, (1.53, 55.8)),
    (0.84927, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.587, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.21551, 5.52296e-03, -8.32592e-02, 1.59944e-01, -3.49912e-01, -8.63381e-02, 0.0, 0.0),
    3: (1.20839, -5.05493e-02, -3.76059e-01, 2.16474e-01, -2.52349e-01, 8.29004e-02, 0.0, 0.0),
    4: (-1.0, -1.16155e-01, -3.90162e-01, -1.30621e-01, 2.80938e-01, -1.23861e-01, 0.0, 0.0),
    5: (-2.6522, -4.42843e-02, -1.98292e-01, 4.08081e-02, -6.14932e-02, 5.39073e-02, 0.0, 0.0),
    6: (-1.0, -2.63666e-02, -4.98178e-02, 4.86535e-02, 7.75483e-02, -4.25002e-03, 0.0, 0.0),
    7: (-1.0, -5.15704e-02, -1.11999e-01, -4.16456e-02, 3.30759e-03, 7.30652e-02, 0.0, 0.0),
    8: (-1.0, -1.6369e-01, -1.83122e-02, 3.23469e-02, -2.15157e-01, 4.63082e-02, 0.0, 0.0),
    9: (-1.0, -2.06562e-01, -8.98626e-02, -8.4484e-02, 6.65211e-02, 8.52761e-02, 0.0, 0.0),
    10: (18.3417, 4.43442e-02, -2.41806e-01, 8.48751e-01, -2.46022e+00, 3.68492e+00, -2.56186e+00, 6.69751e-01),
    11: (-3.17483, -5.99222e-02, 4.6416e-02, 3.60941e-01, -2.91794e-01, -6.13306e-02, 1.22712e-01, -3.26883e-02),
    12: (3.0, -3.52622e-01, 4.12293e-01, -3.53899e-01, 1.89194e-01, -5.47581e-02, 1.05853e-02, -1.82242e-03),
    13: (-6.50584, -2.29451e-01, 2.23037e-01, -1.69827e-01, 8.37263e-02, -2.55273e-02, 4.32667e-03, -3.11165e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-3")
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
