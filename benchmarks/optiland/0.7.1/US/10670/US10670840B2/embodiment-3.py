"""US10670840B2/embodiment-3: miniature camera lens, 5 elements, 8.75 mm, f/2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.75 / 2.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.921, 24)),  # 1
    (INF, 0.2, None),
    (2.668, 0.561, (1.544, 55.9)),
    (4.495, 0.269, None),
    (INF, 0.232, None),  # 5: stop
    (-6.13, 0.293, (1.642, 22.5)),
    (3.738, 0.301, None),
    (INF, 0.107, None),
    (3.493, 0.659, (1.671, 19.3)),
    (100.0, 0.107, None),  # 10
    (6.757, 0.875, (1.544, 56)),
    (-2.727, 0.04, None),
    (3.13, 0.462, (1.584, 28.2)),
    (1.348, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 4.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.53989, 1.1326e-04, 3.452e-03, -3.3133e-03, 7.8641e-04, -1.8107e-04, 0.0, 0.0),
    4: (-13.773, 1.5819e-02, -1.64e-03, 1.0227e-03, -1.6664e-03, 2.1179e-04, 0.0, 0.0),
    6: (-77.381, -1.1483e-01, 1.3944e-01, -8.2408e-02, 2.6725e-02, -4.5558e-03, 3.0717e-04, 0.0),
    7: (-5.7497, -1.2405e-01, 1.2782e-01, -5.4463e-02, 5.858e-03, 3.0857e-03, -1.0421e-03, 9.179e-05),
    9: (-3.0749, -4.7438e-02, -2.3459e-03, 2.4705e-02, -1.5522e-02, 4.2991e-03, -5.3725e-04, 2.4506e-05),
    10: (-99.0, 3.3127e-02, -1.1864e-01, 1.2602e-01, -6.8475e-02, 2.0565e-02, -3.2972e-03, 2.2695e-04),
    11: (-11.477, 7.7569e-02, -1.4989e-01, 1.3996e-01, -6.7694e-02, 1.7316e-02, -2.3017e-03, 1.278e-04),
    12: (-26.643, 7.6913e-03, -7.8236e-02, 1.034e-01, -6.3023e-02, 1.9834e-02, -3.1974e-03, 2.101e-04),
    13: (-14.214, 4.6259e-02, -1.7295e-01, 2.2448e-01, -1.5595e-01, 5.9342e-02, -1.1658e-02, 9.2863e-04),
    14: (-6.2326, 8.3176e-02, -1.3962e-01, 1.5028e-01, -1.0349e-01, 4.2319e-02, -9.2595e-03, 8.3402e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670840B2/embodiment-3")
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
