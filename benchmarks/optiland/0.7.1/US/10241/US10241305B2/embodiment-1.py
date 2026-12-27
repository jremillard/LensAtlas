"""US10241305B2/embodiment-1: miniature camera lens, 6 elements, 3.76 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.388, None),  # 1: stop
    (1.577, 0.508, (1.545, 56.1)),
    (3.951, 0.197, None),
    (2.409, 0.22, (1.639, 23.5)),
    (1.797, 0.23, None),  # 5
    (INF, 0.038, None),
    (6.826, 0.55, (1.544, 56)),
    (-2.697, 0.059, None),
    (-2.351, 0.367, (1.671, 19.3)),
    (-7.985, 0.287, None),  # 10
    (5.917, 0.624, (1.671, 19.3)),
    (-2.79, 0.214, None),
    (INF, 0.35, (1.633, 23.4)),
    (1.302, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.79167, -2.4452e-02, -1.0117e-02, 9.5075e-03, -2.4953e-02, 1.7657e-02, -6.8207e-03, 0.0),
    3: (-15.123, -7.3917e-02, 8.5589e-02, -3.8619e-02, 2.6333e-02, -2.8356e-02, 1.4325e-02, 0.0),
    4: (-36.926, -3.1279e-02, -4.8528e-01, 1.3388e+00, -1.6299e+00, 9.8794e-01, -2.5707e-01, 0.0),
    5: (-13.315, 4.7394e-03, -3.0258e-01, 9.1181e-01, -1.0304e+00, 5.6721e-01, -1.1929e-01, 0.0),
    7: (21.076, -3.9712e-02, -8.8807e-02, -2.6025e-02, 1.9852e-01, -2.2649e-01, 9.4615e-02, 0.0),
    8: (-1.2915, 2.1109e-01, -8.6419e-01, 1.3344e+00, -9.938e-01, 3.1436e-01, -2.7511e-02, 0.0),
    9: (-0.050039, 1.8937e-01, -7.7389e-01, 1.4297e+00, -1.0596e+00, 2.0562e-01, 1.2297e-01, -5.1565e-02),
    10: (-12.079, -6.612e-02, -2.6857e-01, 6.8946e-01, -7.4247e-01, 4.5588e-01, -1.5022e-01, 2.0155e-02),
    11: (1.3494, 1.5539e-02, -2.35e-01, 1.4487e-01, 9.1386e-03, -6.1091e-02, 2.7448e-02, -3.5487e-03),
    12: (-18.082, 1.7415e-01, -3.8659e-01, 2.7403e-01, -1.0925e-01, 2.9679e-02, -5.1938e-03, 4.1376e-04),
    13: (-1.0, -2.4517e-01, -5.5432e-02, 1.0919e-01, -2.9272e-02, -6.4748e-04, 1.1894e-03, -1.2219e-04),
    14: (-7.5094, -2.0283e-01, 1.1709e-01, -4.2121e-02, 9.7667e-03, -1.4748e-03, 1.2967e-04, -4.8162e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-1")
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
