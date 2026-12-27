"""US10578838B2/embodiment-1: miniature camera lens, 5 elements, 4.99 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.99 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.392, None),  # 1: stop
    (1.387, 0.59, (1.545, 56)),
    (6.667, 0.19, None),
    (-8.733, 0.27, (1.681, 18.7)),
    (6.807, 0.183, None),  # 5
    (INF, 0.169, None),
    (74.539, 0.446, (1.65, 21.5)),
    (-10.78, 0.653, None),
    (-4.524, 0.323, (1.584, 28.2)),
    (-3.07, 0.971, None),  # 10
    (-2.027, 0.32, (1.544, 55.9)),
    (INF, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.69029, -3.9972e-02, 1.6028e-01, -1.1676e+00, 4.611e+00, -1.1463e+01, 1.7876e+01, -1.7028e+01, 9.0525e+00, -2.0636e+00),
    3: (6.6511, -3.8756e-04, 8.7393e-02, -5.3386e-01, 3.0822e+00, -1.0539e+01, 2.2483e+01, -2.9044e+01, 2.0849e+01, -6.3854e+00),
    4: (89.897, 7.6386e-02, -1.5911e-01, 2.0266e+00, -1.0033e+01, 2.963e+01, -5.3903e+01, 5.8937e+01, -3.5396e+01, 8.9104e+00),
    5: (-13.238, 5.3243e-02, 5.5133e-01, -4.1735e+00, 2.3581e+01, -8.2593e+01, 1.805e+02, -2.3877e+02, 1.7495e+02, -5.4518e+01),
    7: (90.0, -1.0524e-01, -8.0546e-02, 4.5157e-01, -1.1287e+00, 2.0514e+00, -2.6113e+00, 2.3993e+00, -1.2812e+00, 2.6854e-01),
    8: (-19.806, -1.2209e-01, 6.3303e-02, -4.8264e-01, 1.7394e+00, -3.6039e+00, 4.6651e+00, -3.6964e+00, 1.655e+00, -3.1784e-01),
    9: (3.9617, 5.9306e-04, -5.175e-02, -3.984e-01, 1.058e+00, -1.5813e+00, 1.4349e+00, -7.539e-01, 2.1162e-01, -2.4592e-02),
    10: (-6.8195, 6.9263e-02, -1.1475e-01, 2.5594e-02, 1.8698e-02, -2.3712e-02, 2.2972e-02, -1.261e-02, 3.2828e-03, -3.2342e-04),
    11: (-1.5023, 8.0346e-02, -5.9756e-02, 2.1205e-02, -2.7673e-03, -9.3139e-04, 5.6769e-04, -1.2639e-04, 1.3463e-05, -5.6728e-07),
    12: (0.0, -3.0997e-03, -8.1723e-03, -1.8845e-03, 3.2523e-03, -1.5173e-03, 3.8461e-04, -5.7327e-05, 4.7637e-06, -1.6995e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578838B2/embodiment-1")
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
