"""US11828910B2/embodiment-10: wide-angle lens, 5 elements, 2.87 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.87 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.071, None),  # 1: stop
    (2.224, 0.735, (1.545, 56.1)),
    (-9.266, 0.15, None),
    (INF, 0.142, None),
    (100.0, 0.214, (1.686, 18.4)),  # 5
    (6.294, 0.249, None),
    (-2.784, 0.39, (1.566, 37.4)),
    (14.077, 0.044, None),
    (1.728, 0.534, (1.544, 56)),
    (-1.069, 0.199, None),  # 10
    (4.084, 0.3, (1.545, 56.1)),
    (0.694, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-22.667, 1.2539e-01, 4.8732e-01, -5.742e+00, 2.1414e+01, -3.7843e+01, 2.5869e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.0595e-01, -8.2287e-02, 2.6324e-01, -6.1822e-01, 1.4556e+00, -1.1095e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -4.9238e-01, 6.2324e-01, -3.7455e+00, 1.1461e+01, -1.3576e+01, 6.1343e+00, -4.0858e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.0216e-01, 7.2788e-03, -3.9732e-01, 1.5973e+00, -1.5042e+00, 4.3203e-01, 1.9162e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.0656, 2.9377e-01, -1.1159e+00, 3.6494e+00, -8.0946e+00, 1.0968e+01, -8.7916e+00, 3.8698e+00, -7.253e-01, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 9.2394e-02, -2.4133e+00, 6.1838e+00, -8.5536e+00, 7.3299e+00, -3.9142e+00, 1.2075e+00, -1.6465e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-0.35825, 2.4262e-01, -1.1816e+00, 2.511e+00, -3.5782e+00, 3.2928e+00, -1.9436e+00, 7.2583e-01, -1.6513e-01, 2.0863e-02, -1.123e-03, 0.0, 0.0),
    10: (-0.99511, 1.0306e+00, -7.1961e-01, 4.7592e-02, 6.0567e-03, 3.2286e-01, -4.078e-01, 2.4152e-01, -8.3087e-02, 1.708e-02, -1.953e-03, 9.5743e-05, 0.0),
    11: (0.0, 1.9256e-01, -1.7323e+00, 3.881e+00, -5.0785e+00, 4.2731e+00, -2.389e+00, 9.043e-01, -2.3293e-01, 4.0264e-02, -4.4748e-03, 2.8918e-04, -8.2654e-06),
    12: (-0.96713, -1.0003e+00, 1.1445e+00, -1.0658e+00, 7.4111e-01, -3.8054e-01, 1.4439e-01, -4.0289e-02, 8.1249e-03, -1.1453e-03, 1.0638e-04, -5.8197e-06, 1.4136e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-10")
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
