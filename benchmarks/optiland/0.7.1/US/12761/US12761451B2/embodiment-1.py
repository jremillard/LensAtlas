"""US12761451B2/embodiment-1: wide-angle lens, 6 elements, 1.83 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.83 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.1383, 0.586, (1.544, 56)),  # 1
    (0.8455, 1.149, None),
    (INF, -0.301, None),
    (1.8093, 1.148, (1.614, 25.6)),
    (2.8099, 0.115, None),  # 5
    (INF, 0.021, None),  # 6: stop
    (5.337, 0.944, (1.544, 56)),
    (-285.2223, 0.08, None),
    (INF, -0.007, None),
    (2.0829, 0.784, (1.544, 56)),  # 10
    (-1.8665, 0.238, None),
    (-0.7616, 0.459, (1.66, 20.4)),
    (-1.7386, 0.03, None),
    (1.2824, 1.239, (1.544, 56)),
    (5.1054, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.114, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.58511, -2.9816205e-02, 8.6477456e-03, -9.9255836e-04, 4.6499678e-05, 0.0, 0.0, 0.0),
    2: (-0.84997, -9.688823e-02, -4.3844654e-03, -5.7127446e-03, 1.4484067e-02, -3.2155432e-03, 0.0, 0.0),
    4: (-1.83851, 1.9416733e-02, -1.0706548e-02, -1.816445e-03, 2.3229559e-02, -1.1410745e-02, 0.0, 0.0),
    5: (-34.0416, 3.6316436e-01, -3.629845e-01, 1.9452745e+00, -3.9413576e+00, 3.9889209e+00, 0.0, 0.0),
    7: (-5.05045, 1.050758e-01, 3.1982228e-01, -1.571298e+00, 7.0877033e+00, -1.4085698e+01, 1.0440707e+01, 0.0),
    8: (5.0, -5.8353401e-01, 1.4999205e+00, -2.953338e+00, 3.8907612e+00, -3.008719e+00, 1.083017e+00, 0.0),
    10: (-24.6538, -2.2914054e-01, 5.2994486e-01, -7.0883458e-01, 6.1265471e-01, -2.9743805e-01, 6.7519218e-02, 0.0),
    11: (-5.61913, -4.2360922e-02, -1.6032408e-01, -3.1737756e-01, 1.256752e+00, -1.5628421e+00, 8.9763004e-01, -1.9369902e-01),
    12: (-0.795714, 1.0743369e+00, -2.0667231e+00, 2.4216063e+00, -1.4381449e+00, -7.6921067e-02, 5.5120803e-01, -1.9024389e-01),
    13: (0.219165, 4.1719638e-01, -6.078324e-01, 6.8077418e-01, -5.1030247e-01, 2.3372337e-01, -5.8080774e-02, 6.2253405e-03),
    14: (-1.0694, -2.5264623e-01, 1.8931389e-01, -1.3231218e-01, 6.4263368e-02, -2.0609108e-02, 3.7830314e-03, -2.8915237e-04),
    15: (-77.4598, 3.5311336e-02, -2.9160004e-02, 8.1941144e-03, -1.0908332e-03, 4.8790996e-05, 8.4135287e-07, -1.3879407e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12761451B2/embodiment-1")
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
