"""US10890738B2/embodiment-4: miniature camera lens, 5 elements, 5.5 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.5 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.53, None),  # 1: stop
    (1.319, 0.798, (1.545, 56.1)),
    (39.583, 0.036, None),
    (-31.433, 0.225, (1.669, 19.4)),
    (6.793, 0.467, None),  # 5
    (INF, 0.141, None),
    (-3.729, 0.235, (1.639, 23.5)),
    (16.099, 0.948, None),
    (-5.481, 0.553, (1.669, 19.4)),
    (-2.564, 0.054, None),  # 10
    (-2.168, 0.28, (1.544, 56)),
    (-12.955, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.497, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.014274, -1.8903e-02, 8.6771e-02, -3.3632e-01, 6.5509e-01, -7.3738e-01, 4.3535e-01, -1.0962e-01, 0.0),
    3: (0.0, 1.4664e-01, -3.8412e-01, 5.3506e-01, -3.9963e-01, 1.2118e-01, -9.9945e-03, 0.0, 0.0),
    4: (0.0, 2.1271e-01, -4.1275e-01, 6.85e-01, -6.0199e-01, 2.684e-01, -5.7238e-02, 0.0, 0.0),
    5: (7.3562, 1.335e-01, -1.3425e-01, 4.8687e-01, -8.2617e-01, 8.3563e-01, -4.34e-01, 0.0, 0.0),
    7: (2.1146, 1.273e-01, -1.6295e-01, -2.3434e-02, 1.7229e-01, -5.6417e-01, 0.0, 0.0, 0.0),
    8: (0.0, 2.1009e-01, -7.2332e-02, 8.3174e-02, -6.2084e-02, -2.4059e-01, 2.2554e-01, 0.0, 0.0),
    9: (-1.2771, -6.7589e-02, 5.4068e-02, -2.0275e-01, 2.9638e-01, -2.1525e-01, 7.9859e-02, -1.1729e-02, 0.0),
    10: (-0.00068773, -4.7659e-02, -6.3244e-02, 1.7384e-01, -1.8936e-01, 9.5995e-02, -2.1701e-02, 1.7502e-03, 0.0),
    11: (-1.0, -7.7705e-02, -6.6311e-02, 4.5682e-01, -6.2743e-01, 4.119e-01, -1.4377e-01, 2.5818e-02, -1.8865e-03),
    12: (0.0, -1.054e-01, 8.0899e-02, -4.2656e-03, -5.0008e-02, 4.084e-02, -1.5383e-02, 2.9291e-03, -2.2555e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10890738B2/embodiment-4")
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
