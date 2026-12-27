"""US11668898B2/embodiment-1: miniature camera lens, 5 elements, 3.17 mm, f/2.46. Optiland 0.7.1.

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
EPD = 3.17 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.275, None),  # 1: stop
    (0.868, 0.419, (1.544, 56)),
    (2.128, 0.108, None),
    (-21.307, 0.2, (1.705, 14)),
    (-19.545, 0.102, None),  # 5
    (INF, 0.138, None),
    (-6.586, 0.22, (1.634, 23.8)),
    (9.592, 0.21, None),
    (5.16, 0.25, (1.529, 45.4)),
    (42.915, 0.486, None),  # 10
    (7.549, 0.531, (1.559, 40.4)),
    (1.27, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-11.109, 2.0018e+00, -8.8244e+00, 3.625e+01, -9.7452e+01, 1.4967e+02, -1.0254e+02, 0.0, 0.0, 0.0),
    3: (0.0, -1.6718e-01, 2.8126e+00, -3.5381e+01, 2.1359e+02, -7.1881e+02, 1.2382e+03, -8.5727e+02, 0.0, 0.0),
    4: (0.0, -1.1101e-01, 2.8968e+00, -2.8597e+01, 1.8836e+02, -6.7337e+02, 1.2466e+03, -9.2923e+02, 0.0, 0.0),
    5: (0.0, -2.2434e-01, 1.6862e+01, -3.7909e+02, 5.075e+03, -4.0702e+04, 2.0038e+05, -5.9152e+05, 9.5984e+05, -6.5667e+05),
    7: (0.0, -8.353e-01, 7.2277e+00, -9.9203e+01, 8.83e+02, -4.9711e+03, 1.7582e+04, -3.7664e+04, 4.4456e+04, -2.2101e+04),
    8: (0.0, -7.583e-01, 3.2365e+00, -2.0835e+01, 9.5683e+01, -2.9074e+02, 5.7857e+02, -7.1023e+02, 4.814e+02, -1.3709e+02),
    9: (0.0, -3.4868e-01, 8.7522e-02, -2.8268e-01, 1.3631e+00, -1.3934e+01, 3.9731e+01, -4.8265e+01, 2.7365e+01, -6.039e+00),
    10: (-78.801, -2.3926e-01, 6.4148e-01, -8.3118e-01, -1.513e+00, 5.487e+00, -6.554e+00, 3.9513e+00, -1.2139e+00, 1.5126e-01),
    11: (0.0, -7.7201e-01, 1.2813e+00, -1.354e+00, 9.5031e-01, -4.3768e-01, 1.2991e-01, -2.39e-02, 2.4798e-03, -1.1104e-04),
    12: (-2.6165, -7.4705e-01, 1.0525e+00, -9.7621e-01, 5.9221e-01, -2.364e-01, 6.127e-02, -9.8812e-03, 8.9713e-04, -3.489e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-1")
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
