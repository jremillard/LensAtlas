"""US9091801B2/embodiment-9: miniature camera lens, 5 elements, 3.77 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.77 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.238, None),  # 1: stop
    (1.504, 0.463, (1.535, 55.7)),
    (3.166, 0.05, None),
    (3.134, 0.325, (1.543, 56.5)),
    (4.695, 0.364, None),  # 5
    (-5.923, 0.333, (1.634, 23.8)),
    (-7.692, 0.476, None),
    (-15.118, 0.471, (1.632, 23.4)),
    (21.887, 0.07, None),
    (1.615, 0.899, (1.53, 55.8)),  # 10
    (1.428, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20228, -2.1256e-02, 7.1997e-02, -2.2994e-01, 3.1591e-01, -2.2291e-01, 3.1947e-02, 2.4448e-02),
    3: (-28.291, -1.1085e-01, -1.2551e-01, 7.6396e-01, -1.3548e+00, 1.2806e+00, -4.5754e-01, 0.0),
    4: (-2.2991, -2.4135e-01, 3.2528e-02, 6.8945e-01, -1.1797e+00, 9.9746e-01, -3.135e-01, 0.0),
    5: (-2.2569, -8.5293e-02, -6.1774e-02, 2.2688e-01, -1.6335e-01, -3.7343e-01, 3.3901e-01, 0.0),
    6: (5.0, -1.6206e-01, -2.0004e-01, -2.1738e-01, 2.1188e+00, -5.0467e+00, 5.2337e+00, -1.9352e+00),
    7: (-2.3725, -1.0368e-01, -3.5011e-02, -5.8122e-01, 1.9343e+00, -2.6222e+00, 1.7692e+00, -4.3698e-01),
    8: (2.6225, 3.0938e-01, -6.0053e-01, 5.7172e-01, -3.96e-01, 1.5674e-01, -3.0148e-02, 2.5747e-03),
    9: (5.0, 1.2101e-01, -1.585e-01, 8.9516e-02, -3.8896e-02, 1.2203e-02, -2.1497e-03, 1.5022e-04),
    10: (-1.4683, -3.4105e-01, 2.0063e-01, -7.2039e-02, 1.6732e-02, -2.4296e-03, 1.9924e-04, -7.0989e-06),
    11: (-3.3599, -1.5579e-01, 8.6102e-02, -3.8465e-02, 1.1318e-02, -1.9625e-03, 1.7941e-04, -6.6425e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-9")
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
