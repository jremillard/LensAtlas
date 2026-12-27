"""US8878975B2/embodiment-5: miniature camera lens, 4 elements, 3.62 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.62 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.38794, 0.64, (1.544, 55.9)),  # 1
    (-6.9966, 0.0, None),
    (INF, 0.05, None),  # 3: stop
    (-3.2805, 0.28, (1.64, 23.3)),
    (16.5887, 0.296, None),  # 5
    (INF, 0.434, None),
    (-4.1984, 0.79, (1.544, 55.9)),
    (-1.47587, 0.589, None),
    (-2.89391, 0.3, (1.544, 55.9)),
    (2.30905, 0.3, None),  # 10
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.52331, 2.72518e-01, -2.66822e-01, 2.20492e-01, -1.46094e-01, -4.2415e-03, 9.02792e-03, 3.27407e-11),
    2: (-15.8295, 7.43611e-02, -1.23931e-01, -3.32598e-02, 4.20888e-01, -7.10684e-01, 3.64494e-01, 8.91393e-12),
    4: (0.0, 3.22887e-01, -4.32594e-01, 1.09093e+00, -2.37568e+00, 3.31554e+00, -1.94668e+00, -9.28251e-12),
    5: (-9.03589, 3.09443e-01, -2.42859e-01, 4.24242e-01, -2.0077e-01, -1.76075e-01, 2.88966e-01, 4.50602e-12),
    7: (-0.962813, -3.91769e-02, -6.58919e-02, -1.11138e-02, 6.75164e-02, -6.05388e-02, 1.91192e-03, 7.04684e-11),
    8: (-6.90848, -2.02521e-01, 1.59821e-01, -1.48485e-01, 8.18182e-02, -2.00601e-02, 1.06233e-03, 2.51624e-04),
    9: (0.157381, -2.06699e-01, 8.00396e-02, 7.62068e-04, -5.48009e-03, 1.15976e-03, -8.1439e-05, 0.0),
    10: (-15.6699, -1.21208e-01, 5.35518e-02, -1.77558e-02, 3.81609e-03, -4.9745e-04, 2.79804e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-5")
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
