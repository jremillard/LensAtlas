"""US8717687B2/embodiment-5: miniature camera lens, 5 elements, 2.9 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.9 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.173, None),  # 1: stop
    (1.72517, 0.559, (1.544, 55.9)),
    (-79.3845, 0.181, None),
    (45.5565, 0.23, (1.64, 23.3)),
    (2.39867, 0.163, None),  # 5
    (2.96441, 0.521, (1.544, 55.9)),
    (-187.2226, -0.145, None),
    (INF, 0.44, None),
    (-3.6319, 0.536, (1.544, 55.9)),
    (-0.71594, 0.05, None),  # 10
    (-5.1568, 0.613, (1.544, 55.9)),
    (0.86743, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.588454, -3.72922e-02, 1.16421e-01, -4.89092e-01, 6.96087e-01, -4.01418e-01, -1.04086e-01, 8.3602e-04),
    3: (-1.0, -4.34689e-02, -1.45856e-01, 1.96419e-01, -5.4858e-01, 7.4625e-01, -8.59676e-01, 4.67095e-01),
    4: (10.0, -2.42338e-01, 1.52322e-01, -4.6448e-01, 8.91516e-01, -1.40142e+00, 9.04333e-01, 4.48389e-03),
    5: (-9.18208, -1.6895e-01, 2.29567e-01, -3.2104e-01, 2.08766e-01, -5.15254e-02, -5.30798e-02, 3.82126e-02),
    6: (-60.53, 1.15704e-01, -2.6761e-01, 2.00361e-01, -2.74508e-02, -7.9805e-02, -8.38114e-03, 2.02454e-02),
    7: (-1.0, -1.92444e-01, 4.65231e-01, -7.97091e-01, 5.11173e-01, -1.21986e-02, -1.98598e-01, 8.54452e-02),
    9: (3.48637, -3.16943e-01, 6.09519e-01, -5.35566e-01, 1.84257e-01, -4.80757e-02, -1.39724e-02, 1.04694e-02),
    10: (-3.27542, -2.31577e-01, 2.41338e-01, -3.04666e-02, -3.96223e-02, 7.5508e-03, 1.55473e-03, 1.24712e-03),
    11: (-1.0, 1.77846e-02, -8.09759e-02, 4.74353e-02, -1.49073e-02, 3.04018e-03, -8.615e-04, 2.78319e-04),
    12: (-6.05468, -8.62843e-02, 3.88939e-02, -1.37532e-02, 2.50448e-03, -2.70144e-04, 1.50657e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-5")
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
