"""US8503112B2/embodiment-2: miniature camera lens, 4 elements, 4.26 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.26 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.1625, 0.782, (1.53, 55.8)),  # 1
    (-27.7778, 0.05, None),
    (INF, 0.849, None),  # 3: stop
    (-22.7316, 0.3, (1.634, 23.8)),
    (5.6178, 0.141, None),  # 5
    (-19.9217, 2.756, (1.544, 55.9)),
    (-1.33124, 0.07, None),
    (1.78609, 0.661, (1.65, 21.4)),
    (0.91431, 1.4, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.253, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.12391e-03, -8.33553e-04, -3.78405e-03, 1.27356e-03, -5.4389e-04, 0.0, 0.0),
    2: (-1.0, -1.41991e-02, -9.90083e-03, 2.04421e-03, -1.92668e-03, 3.6676e-04, 0.0, 0.0),
    4: (31.108, -1.10414e-01, 4.10304e-02, -4.14555e-02, 1.49994e-02, -3.48922e-03, 0.0, 0.0),
    5: (-1.0, -5.10673e-02, 1.22074e-02, -4.01018e-03, 5.16063e-04, 4.24312e-05, 0.0, 0.0),
    6: (-63.4039, 4.33984e-02, -4.70396e-02, 3.25884e-02, -1.50042e-02, 4.23364e-03, -6.44911e-04, 4.0568e-05),
    7: (-2.78356, -2.79889e-02, 1.35335e-03, 1.39017e-04, -1.03406e-04, 8.86911e-06, 5.70628e-07, 0.0),
    8: (-3.87974, -1.2241e-02, -3.36194e-04, 2.69742e-04, -1.53391e-05, -8.36237e-06, 1.63455e-06, -9.20451e-08),
    9: (-2.75964, -1.62446e-02, 1.45319e-03, 1.26345e-04, -8.65122e-05, 1.40078e-05, -1.0168e-06, 2.77644e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8503112B2/embodiment-2")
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
