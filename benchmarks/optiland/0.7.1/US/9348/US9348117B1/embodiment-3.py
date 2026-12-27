"""US9348117B1/embodiment-3: miniature camera lens, 6 elements, 3.76 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.313, None),  # 1: stop
    (1.502, 0.532, (1.544, 55.9)),
    (7.838, 0.116, None),
    (5.266, 0.24, (1.64, 23.3)),
    (2.365, 0.304, None),  # 5
    (18.265, 0.375, (1.544, 55.9)),
    (-3.45, 0.342, None),
    (-0.854, 0.335, (1.64, 23.3)),
    (-1.359, 0.035, None),
    (1.507, 0.503, (1.544, 55.9)),  # 10
    (6.181, 0.396, None),
    (-3.947, 0.355, (1.544, 55.9)),
    (4.27, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.454, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.06487, 5.5904e-03, -1.366e-02, 2.0016e-01, -6.1001e-01, 8.1947e-01, -4.1429e-01, 0.0),
    3: (23.478, -1.0659e-01, 2.3805e-01, -6.0309e-01, 1.1522e+00, -1.2524e+00, 4.5672e-01, 0.0),
    4: (-88.638, -1.6692e-01, 2.7219e-01, -2.4679e-01, -2.2958e-01, 1.3294e+00, -2.1429e+00, 1.0999e+00),
    5: (-9.797, -8.1225e-02, 2.1244e-01, -2.4575e-01, 3.687e-01, -4.6072e-01, 2.5826e-01, 0.0),
    6: (17.46, -1.0389e-01, 4.806e-02, -6.6034e-01, 1.9391e+00, -3.083e+00, 2.7899e+00, -9.9719e-01),
    7: (5.7478, 2.1986e-02, -1.5098e-01, 1.1207e-01, 2.8355e-02, -3.6024e-02, 4.2908e-02, 0.0),
    8: (-4.7023, -2.6241e-02, -1.5707e-01, 4.7957e-01, -3.3465e-01, 5.7402e-03, 7.8773e-02, -2.6829e-02),
    9: (-0.87868, 4.8544e-02, -8.243e-02, 2.2849e-01, -1.4461e-01, 3.2583e-02, -1.9232e-03, 0.0),
    10: (-13.672, -4.0903e-02, -1.3081e-01, 1.8052e-01, -1.383e-01, 5.4094e-02, -9.7233e-03, 6.2408e-04),
    11: (-5.3386, 2.5311e-02, -1.7478e-01, 1.7865e-01, -1.0812e-01, 3.775e-02, -6.8582e-03, 4.9958e-04),
    12: (0.6977, -9.091e-02, 4.531e-02, -1.2802e-02, 5.1967e-03, -1.5726e-03, 2.3486e-04, -1.3291e-05),
    13: (1.1387, -1.6603e-01, 9.751e-02, -4.9686e-02, 1.7677e-02, -3.8989e-03, 4.6133e-04, -2.1973e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348117B1/embodiment-3")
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
