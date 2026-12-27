"""US8879173B2/example-2: miniature camera lens, 4 elements, 3.89 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.89 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.598, 0.34, (1.585, 29)),  # 1
    (1.493, 0.14, None),
    (INF, 0.01, None),  # 3: stop
    (1.114, 0.45, (1.5247, 56.2)),
    (24.224, 1.125, None),  # 5
    (-0.598, 0.35, (1.585, 29)),
    (-1.209, 0.02, None),
    (1.048, 0.86, (1.5247, 56.2)),
    (2.346, 0.28, None),
    (INF, 0.3, (1.5163, 64.1)),  # 10
    (INF, 1.116, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.7229, -1.843e-01, 5.665e-02, 1.98e-02, -1.3e-01, 2.131e-02, 2.4e-01, -1.804e-01),
    2: (-8.523, -1.139e-01, -1.614e-01, 1.731e-01, 2.436e-01, -1.492e-01, -9.29e-01, 9.487e-01),
    4: (-3.15, 1.026e-01, -7.461e-03, -7.196e-02, 8.727e-02, 8.993e-02, -5.004e-02, -4.095e-01),
    5: (-3177.0, 9.059e-02, -5.682e-03, -2.171e-02, -2.385e-01, 1.271e-04, 2.996e-01, -2.937e-01),
    6: (-3.005, -2.15e-01, -2.473e-01, -1.066e-01, 4.96e-02, 1.173e-01, -3.862e-02, -4.574e-01),
    7: (-3.065, -7.001e-02, -4.586e-02, -3.139e-03, 1.211e-02, 8.984e-03, 3.268e-03, -1.849e-03),
    8: (-7.241, -5.166e-03, -1.886e-03, 3.678e-04, 8.219e-05, -3.132e-06, -4.627e-06, 3.669e-07),
    9: (-10.99, -1.009e-02, -9.874e-04, 5.96e-05, 1.283e-05, 2.616e-06, 6.416e-07, -2.415e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879173B2/example-2")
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
