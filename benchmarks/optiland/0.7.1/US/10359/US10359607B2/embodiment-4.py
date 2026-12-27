"""US10359607B2/embodiment-4: wide-angle lens, 5 elements, 1.82 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.82 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.229, 0.516, (1.545, 56.1)),  # 1
    (5.016, 0.518, None),
    (INF, -0.009, None),  # 3: stop
    (2.97, 1.083, (1.545, 56.1)),
    (-0.941, -0.278, None),  # 5
    (INF, 0.308, None),
    (2.425, 0.25, (1.66, 20.4)),
    (1.199, 0.325, None),
    (-2.053, 0.68, (1.545, 56.1)),
    (-1.011, 0.398, None),  # 10
    (1.381, 0.32, (1.66, 20.4)),
    (0.8, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-56.078, 1.6901e-01, -1.0699e-01, 5.9071e-02, -2.1023e-02, 4.0634e-03, -4.2112e-04, 0.0),
    2: (20.401, 6.2911e-01, -1.2289e+00, 5.5657e+00, -1.5697e+01, 2.53e+01, -1.5607e+01, 0.0),
    4: (15.157, -3.9526e-02, -9.6677e-02, 7.4654e-02, -3.1159e+00, 5.9623e+00, 0.0, 0.0),
    5: (-1.4206, 2.5753e-03, 1.3901e-01, -3.227e-01, -1.9345e-01, 2.5777e-01, 2.7637e-02, 0.0),
    7: (-6.9364, -4.1062e-01, 6.8298e-01, -8.6139e-01, 5.4879e-01, -2.9832e-01, 0.0, 0.0),
    8: (-2.0378, -4.1928e-01, 5.8782e-01, -4.6498e-01, 1.3963e-01, 1.7798e-02, -1.419e-02, 0.0),
    9: (0.90658, 3.2165e-01, -1.993e-01, -4.4346e-03, 3.8521e-01, -4.8022e-01, 2.4004e-01, -4.4215e-02),
    10: (-1.0857, 9.9196e-02, -2.663e-02, 6.6821e-02, -7.4796e-02, 7.2962e-02, -3.4654e-02, 5.6111e-03),
    11: (-7.9084, -2.6324e-01, 1.1566e-01, -3.0701e-02, -6.8566e-03, 8.6504e-03, -2.3082e-03, 1.9964e-04),
    12: (-4.0507, -2.067e-01, 1.3903e-01, -6.8257e-02, 2.1889e-02, -4.3604e-03, 4.8222e-04, -2.2272e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10359607B2/embodiment-4")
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
