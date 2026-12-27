"""US10782506B2/embodiment-7: wide-angle lens, 6 elements, 1.83 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.83 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-100.0, 0.518, (1.544, 55.9)),  # 1
    (2.912, 0.403, None),
    (INF, 0.067, None),  # 3: stop
    (-43.201, 0.227, (1.66, 20.4)),
    (7.257, 0.051, None),  # 5
    (13.62, 0.66, (1.544, 55.9)),
    (-0.945, -0.2, None),
    (INF, 0.24, None),
    (11.165, 0.919, (1.544, 55.9)),
    (-1.438, 0.281, None),  # 10
    (-0.577, 0.28, (1.66, 20.4)),
    (-1.038, 0.352, None),
    (1.124, 0.3, (1.639, 23.5)),
    (0.924, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (33.804, 1.5727e-01, -5.8766e-02, 1.4725e-02, 7.4826e-03, -3.7295e-03, 4.1923e-04, 0.0),
    2: (-2.6042, 2.9443e-01, 6.5113e-01, -3.9461e+00, 1.133e+01, -1.491e+01, 7.0401e+00, 0.0),
    4: (-90.0, -4.3376e-01, 1.2395e-01, -1.013e+00, -6.6061e+00, 0.0, 0.0, 0.0),
    5: (-74.851, -4.9087e-01, 8.8813e-01, -1.3067e-01, -3.403e+00, 1.737e+00, 0.0, 0.0),
    6: (-86.745, -3.6805e-01, 3.7001e-01, 4.9943e+00, -1.62e+01, 2.0008e+01, -9.0106e+00, 0.0),
    7: (-0.28287, -6.769e-02, -2.9225e-01, 2.5052e+00, -5.9415e+00, 6.9575e+00, -2.5205e+00, -2.5737e-01),
    9: (41.209, -1.2626e-01, 3.279e-01, -1.9351e-01, -1.9137e-01, 3.6604e-01, -2.2802e-01, 5.2665e-02),
    10: (-1.8045, 1.2495e-02, -3.7485e-01, 1.031e+00, -1.414e+00, 1.01e+00, -3.4985e-01, 4.6921e-02),
    11: (-1.6207, 3.5404e-01, -8.8339e-01, 1.8658e+00, -2.348e+00, 1.6197e+00, -5.6302e-01, 7.6913e-02),
    12: (-0.85522, 1.8032e-01, 4.5143e-02, -1.7118e-01, 2.3402e-01, -1.4009e-01, 3.8004e-02, -3.8891e-03),
    13: (-1.3882, -7.3419e-01, 3.5824e-01, -4.688e-01, 4.9699e-01, -2.3618e-01, 5.1713e-02, -4.3327e-03),
    14: (-0.93618, -6.1683e-01, 3.5245e-01, -1.4464e-01, 3.6243e-02, -4.8798e-03, 3.0608e-04, -7.2507e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782506B2/embodiment-7")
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
