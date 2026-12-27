"""US9880373B2/embodiment-5: miniature camera lens, 5 elements, 6.29 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.29 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.52, None),  # 1: stop
    (1.41, 0.836, (1.515, 56.5)),
    (-52.23, 0.232, None),
    (-4.39, 0.294, (1.639, 23.5)),
    (8.233, 0.189, None),  # 5
    (5.937, 0.32, (1.639, 23.5)),
    (4.288, 1.497, None),
    (-3.471, 0.32, (1.544, 56)),
    (6.04, 0.151, None),
    (6.246, 0.925, (1.639, 23.5)),  # 10
    (239.051, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3073, 5.8181e-02, 1.5749e-02, -2.2002e-02, 3.1914e-02, -1.5084e-02, 0.0, 0.0),
    3: (-41.469, 7.1849e-02, -1.2563e-01, 1.4774e-01, -1.2165e-01, 4.2911e-02, 0.0, 0.0),
    4: (-89.586, 3.1579e-02, -2.59e-01, 5.9136e-01, -7.4219e-01, 5.4171e-01, -1.6756e-01, 0.0),
    5: (-89.917, 5.5627e-02, -5.9135e-01, 1.0812e+00, -1.0069e+00, 5.0507e-01, -1.5249e-01, 0.0),
    6: (-88.785, -4.3733e-02, -2.0587e-01, -7.0561e-01, 2.6084e+00, -3.245e+00, 1.2714e+00, 0.0),
    7: (-1.0004, 6.9505e-02, -2.5666e-02, -2.0565e-01, 6.9643e-01, -7.2301e-01, 2.4963e-01, 0.0),
    8: (-28.039, -5.157e-02, 1.0335e-02, 1.5471e-04, 1.5352e-03, -7.3319e-04, 1.1659e-04, -6.4457e-06),
    9: (-89.107, 4.0472e-02, -4.0767e-02, 1.6932e-02, -4.7526e-03, 8.5464e-04, -8.614e-05, 3.6181e-06),
    10: (-1.0193, -5.3868e-02, 4.6222e-02, -2.6356e-02, 6.9186e-03, -8.8172e-04, 5.2346e-05, -1.1464e-06),
    11: (-87.813, -5.8748e-02, 1.4231e-02, 1.6336e-03, -2.8505e-03, 7.5282e-04, -7.6213e-05, 2.6731e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880373B2/embodiment-5")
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
