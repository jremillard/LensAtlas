"""US11487089B2/embodiment-8: miniature camera lens, 5 elements, 3.38 mm, f/2.25. Optiland 0.7.1.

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
EPD = 3.38 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.253, None),  # 1: stop
    (1.09, 0.576, (1.545, 56.1)),
    (4.124, 0.062, None),
    (-22.901, 0.171, (1.686, 18.4)),
    (5.304, 0.106, None),  # 5
    (INF, 0.109, None),
    (25.963, 0.222, (1.686, 18.4)),
    (-228.833, 0.228, None),
    (INF, 0.273, None),
    (-16.392, 0.403, (1.566, 37.4)),  # 10
    (-2.177, 0.341, None),
    (-9.03, 0.356, (1.544, 56)),
    (1.634, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.304, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -9.4464e-03, -5.2099e-02, 9.0945e-02, -4.8303e-01, 7.3317e-01, -7.9792e-01, 0.0, 0.0, 0.0),
    3: (0.0, -2.9435e-01, 1.5954e-01, 1.8095e+00, -3.5319e+00, -2.2455e+00, 5.4376e+00, 0.0, 0.0, 0.0),
    4: (0.0, -2.2411e-01, 1.5954e+00, -1.5143e+00, 1.4218e+00, -5.8163e+00, 6.8951e+00, 0.0, 0.0, 0.0),
    5: (0.0, -5.217e-02, 1.6532e+00, -1.9377e+00, -5.6414e-01, 7.5392e+00, -7.522e+00, 0.0, 0.0, 0.0),
    7: (0.0, -6.2583e-01, 1.8984e+00, -1.8923e+01, 1.1281e+02, -3.8444e+02, 7.0062e+02, -5.6388e+02, 7.2194e+01, 0.0),
    8: (0.0, -3.3798e-01, -1.2977e+00, 1.4004e+01, -8.7136e+01, 3.404e+02, -8.312e+02, 1.228e+03, -9.9897e+02, 3.4199e+02),
    10: (0.0, 8.8722e-02, -3.6693e-01, -2.2994e-01, 1.9858e+00, -3.9652e+00, 4.1134e+00, -2.3258e+00, 6.7641e-01, -7.9243e-02),
    11: (-1.0, 3.2137e-01, -6.6022e-01, 7.5236e-01, -4.7587e-01, 1.6473e-01, -3.1703e-02, 6.2728e-03, -1.9383e-03, 2.7585e-04),
    12: (0.0, -1.2425e-01, -3.5059e-01, 7.3474e-01, -5.9052e-01, 2.636e-01, -7.0993e-02, 1.1504e-02, -1.0345e-03, 3.9656e-05),
    13: (-1.0, -3.6904e-01, 2.244e-01, -9.8451e-02, 3.1041e-02, -7.8172e-03, 1.7967e-03, -3.6166e-04, 4.8011e-05, -2.7719e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487089B2/embodiment-8")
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
