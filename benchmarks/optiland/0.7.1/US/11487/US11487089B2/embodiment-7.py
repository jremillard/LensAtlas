"""US11487089B2/embodiment-7: miniature camera lens, 5 elements, 3.07 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.07 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.257, None),  # 1: stop
    (1.019, 0.438, (1.544, 56)),
    (3.089, 0.075, None),
    (-186.332, 0.16, (1.679, 18.4)),
    (7.609, 0.111, None),  # 5
    (INF, 0.125, None),
    (-13.533, 0.23, (1.679, 18.4)),
    (-153.846, 0.408, None),
    (-17.12, 0.563, (1.562, 44.6)),
    (-1.127, 0.28, None),  # 10
    (-2.292, 0.291, (1.544, 56)),
    (1.532, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.6099e-02, 3.3168e-01, -2.1492e+00, 7.4544e+00, -1.6735e+01, 2.1547e+01, -1.4224e+01, 0.0, 0.0),
    3: (0.0, -1.1607e-01, -7.0722e-01, 5.6563e+00, -2.53e+01, 7.4967e+01, -1.3131e+02, 9.1669e+01, 0.0, 0.0),
    4: (0.0, -7.8364e-02, 7.5027e-01, 2.2897e-01, -2.8196e+00, 1.8892e+01, -5.6428e+01, 5.2181e+01, 0.0, 0.0),
    5: (0.0, 3.7896e-02, 1.448e+00, -7.0119e+00, 5.3732e+01, -2.2202e+02, 4.7319e+02, -4.003e+02, 0.0, 0.0),
    7: (0.0, -5.3381e-01, 1.9493e+00, -2.1121e+01, 1.2132e+02, -3.194e+02, 8.2713e-02, 2.0385e+03, -4.3583e+03, 2.8799e+03),
    8: (0.0, -3.1215e-01, 7.1772e-02, -7.8918e-01, 6.123e+00, -2.087e+01, 4.0356e+01, -4.1352e+01, 1.8931e+01, -2.3302e+00),
    9: (0.0, 6.9316e-02, -1.9258e-01, 2.3053e-01, -2.8722e-01, 2.6324e-01, -1.3898e-01, 4.0644e-02, -6.1727e-03, 3.8113e-04),
    10: (-1.0, 4.2754e-01, -6.0775e-01, 6.8106e-01, -4.5022e-01, 1.7119e-01, -3.7427e-02, 4.629e-03, -3.2284e-04, 1.259e-05),
    11: (0.0, 1.2133e-01, -6.717e-01, 9.996e-01, -7.2711e-01, 3.1522e-01, -8.6643e-02, 1.4951e-02, -1.4824e-03, 6.4333e-05),
    12: (-1.0, -3.9542e-01, 3.0135e-01, -2.1085e-01, 1.2318e-01, -5.3791e-02, 1.5951e-02, -2.9709e-03, 3.1013e-04, -1.3733e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-7")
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
