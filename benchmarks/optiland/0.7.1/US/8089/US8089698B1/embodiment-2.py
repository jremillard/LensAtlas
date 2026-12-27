"""US8089698B1/embodiment-2: wide-angle lens, 4 elements, 0.69 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.69 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.7536, 2.284, (1.53, 55.8)),  # 1
    (0.67603, 1.553, None),
    (1.81783, 2.5, (1.634, 23.8)),
    (9.0386, 0.218, None),
    (INF, 0.111, None),  # 5: stop
    (4.4105, 0.951, (1.514, 56.8)),
    (-1.56977, 0.165, None),
    (-13.5704, 1.118, (1.514, 56.8)),
    (-0.98887, 0.354, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.32473, -8.67784e-04, 8.69219e-06, 4.97169e-08, -1.41011e-09),
    2: (-0.915443, -1.9097e-02, -9.97416e-03, 1.56406e-03, -6.3519e-04),
    3: (-0.418775, 9.08922e-03, -3.61531e-03, 1.21231e-03, -1.4654e-04),
    4: (5.0, 8.74404e-02, -1.47981e-02, -1.92328e-02, 8.8719e-02),
    6: (4.14588, -1.4276e-02, 4.60424e-02, -6.39053e-02, 2.96453e-02),
    7: (-0.165566, 1.42352e-01, -3.04679e-01, 1.86984e-01, -2.97659e-02),
    8: (-1.0, 5.70977e-02, -1.47259e-01, 4.00825e-02, -1.55294e-02),
    9: (-0.648809, 1.84832e-01, 1.16912e-02, -4.07328e-02, 1.22181e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8089698B1/embodiment-2")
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
