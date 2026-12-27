"""US12468121B2/embodiment-2: wide-angle lens, 6 elements, 2.77 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.77 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.8238, 0.372, (1.545, 56.1)),
    (5.3616, 0.063, None),
    (INF, 0.247, None),
    (-15.7077, 0.191, (1.65, 21.8)),  # 5
    (7.6207, -0.027, None),
    (INF, 0.125, None),
    (4.3309, 0.686, (1.544, 56)),
    (-2.7876, 0.309, None),
    (-0.7358, 0.255, (1.686, 18.4)),  # 10
    (-1.287, 0.02, None),
    (2.2097, 0.368, (1.544, 56)),
    (INF, 0.02, None),
    (0.6435, 0.28, (1.534, 56)),
    (0.5897, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.484, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-2.89696, 5.06173883e-02, -7.66062218e-02, 1.23947915e-01, -2.25023985e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (26.091, -8.45209525e-02, -9.69754464e-02, -2.1486496e-02, -1.36497967e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-90.0, -3.08382388e-01, 3.30902045e-01, -9.57063773e-01, 1.45230008e+00, -7.56834003e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-12.9372, -3.99327843e-01, 5.98619917e-01, -1.19265597e+00, 1.60552593e+00, -7.52140751e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -9.44774797e-02, 5.86993728e-02, -1.77470929e-01, 2.12569582e-01, -1.06991051e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.171672, -1.03063358e-01, -2.04626463e-01, 9.63389882e-01, -1.81219681e+00, 1.72765366e+00, -8.25049398e-01, 1.5391117e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.01042, 1.2220864e-01, -1.05403601e+00, 5.01869277e+00, -1.21424359e+01, 1.82490307e+01, -1.80619468e+01, 1.21226796e+01, -5.44990155e+00, 1.49858293e+00, -1.90059762e-01, 0.0, 0.0, 0.0, 0.0),
    11: (-0.613673, -3.88609805e-01, 8.4603801e-01, -9.92163318e-01, 7.568953e-01, -3.23351207e-01, 7.18825673e-02, -6.80633939e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-3.90784, 4.84709447e-02, 1.89902163e-01, -5.62473863e-01, 6.09943432e-01, -3.78352505e-01, 1.45374901e-01, -3.54959905e-02, 5.47296102e-03, -4.97169925e-04, 2.06093743e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 2.9967131e-01, 6.96260124e-02, -8.19392909e-01, 1.17477933e+00, -9.52310056e-01, 5.10423072e-01, -1.87137466e-01, 4.67278688e-02, -7.74408825e-03, 8.07943607e-04, -4.75806559e-05, 1.19162142e-06, 0.0, 0.0),
    14: (-3.36707, 1.16299386e-01, -6.50288921e-01, 8.83398719e-01, -7.98874217e-01, 4.46238504e-01, -1.07392381e-01, -2.73833415e-02, 3.06646813e-02, -1.13898422e-02, 2.4548875e-03, -3.33492962e-04, 2.82627549e-05, -1.37049468e-06, 2.91200849e-08),
    15: (-1.93787, -2.0307421e-01, -2.06755391e-02, 1.54186976e-01, -1.7837289e-01, 1.33316457e-01, -6.98517332e-02, 2.5915593e-02, -6.82418891e-03, 1.26688189e-03, -1.62093883e-04, 1.3597446e-05, -6.72512475e-07, 1.48461491e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
