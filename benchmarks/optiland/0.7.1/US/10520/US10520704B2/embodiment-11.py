"""US10520704B2/embodiment-11: miniature camera lens, 7 elements, 5.35 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.35 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.448, 1.2, (1.545, 56)),  # 1
    (2.006, 4.308, None),
    (-1.798, 0.8, (1.671, 19.5)),
    (-2.989, 0.1, None),
    (11.852, 0.924, (1.544, 56)),  # 5
    (-11.274, -0.171, None),
    (INF, 0.241, None),  # 7: stop
    (5.639, 2.5, (1.639, 23.5)),
    (19.911, 0.1, None),
    (7.566, 3.629, (1.534, 55.9)),  # 10
    (-2.111, 0.018, (1.485, 53.2)),
    (-2.568, 1.388, (1.671, 19.5)),
    (-9.601, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.969, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.65625, -1.9993e-03, -9.1278e-05, 2.6145e-06, 1.3834e-07),
    2: (-0.63154, -3.274e-03, -3.5866e-04, -1.1282e-05, -1.667e-08),
    3: (-2.4924, -3.1092e-03, -8.0153e-04, 1.5146e-04, -7.0283e-06),
    4: (-4.8295, -6.9546e-04, -2.4911e-04, 8.6026e-05, -4.4108e-06),
    5: (-33.263, -4.7405e-03, 5.9434e-04, -1.9864e-06, -7.0044e-07),
    6: (11.5, -5.414e-03, 9.6206e-04, -7.463e-05, 5.0391e-06),
    8: (1.2022, -2.9402e-03, 1.0938e-04, -1.3678e-05, -2.2746e-07),
    9: (-30.981, -3.9445e-03, 1.0257e-04, -2.4231e-05, 1.3934e-06),
    10: (-6.2881, -2.927e-03, 3.5719e-04, -4.8006e-05, 1.6735e-06),
    11: (-1.0394, 6.0572e-03, -2.7453e-04, -2.4234e-04, 2.5312e-05),
    12: (-1.547, -1.1783e-02, 2.1933e-04, 3.004e-05, 3.5583e-06),
    13: (-12.501, -2.1109e-04, 2.9739e-04, 2.7112e-06, 6.1424e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-11")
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
