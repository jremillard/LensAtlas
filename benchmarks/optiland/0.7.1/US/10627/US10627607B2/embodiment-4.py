"""US10627607B2/embodiment-4: miniature camera lens, 8 elements, 2.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (126.554, 1.08, (1.5441, 56.09)),  # 1
    (4.401, 3.436, None),
    (-6.881, 1.668, (1.65038, 21.52)),
    (-87.673, 0.1, None),
    (-198.122, 1.494, (1.63493, 23.89)),  # 5
    (-5.977, 0.215, None),
    (2.797, 1.243, (1.5441, 56.09)),
    (24.952, 0.393, None),
    (INF, 0.266, None),  # 9: stop
    (11.087, 1.196, (1.5441, 56.09)),  # 10
    (-2.221, 0.025, None),
    (-2.014, 0.28, (1.65038, 21.52)),
    (21.007, 0.102, None),
    (4.236, 0.893, (1.5348, 55.71)),
    (-3.81, 0.05, None),  # 15
    (2.858, 0.864, (1.5348, 55.71)),
    (1.351, 0.38, None),
    (INF, 0.11, (1.5168, 64.2)),
    (INF, 0.525, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 5.3833e-03, -2.8836e-04, 7.7247e-06, -1.1142e-07, 7.2876e-10),
    2: (-0.6849, 8.0491e-03, 2.3862e-04, -5.5343e-05, 2.587e-07, 6.558e-08),
    3: (0.0, 3.4931e-04, 2.6836e-05, -3.7397e-09, 0.0, 0.0),
    4: (0.0, -4.9232e-05, -9.7557e-06, 0.0, 0.0, 0.0),
    5: (35.0, 4.7503e-04, 1.7986e-05, 0.0, 0.0, 0.0),
    6: (-6.689, 5.5556e-04, -3.4418e-05, 6.9002e-06, 0.0, 0.0),
    7: (-0.2081, -1.6342e-03, -5.9719e-04, -1.5857e-04, -1.087e-04, 0.0),
    8: (0.0, -7.0778e-03, -3.5825e-03, 5.8982e-04, -5.4109e-05, 0.0),
    10: (-0.125, -1.8595e-02, 1.7433e-02, -3.7087e-02, 3.0467e-02, 0.0),
    11: (1.7037, -3.7158e-02, -1.6986e-02, -4.2818e-02, 3.0813e-02, 0.0),
    12: (1.2046, 9.174e-03, -3.9289e-02, 6.5257e-04, 9.395e-03, 0.0),
    13: (0.1198, -5.4959e-02, 2.3769e-02, -5.2484e-03, 9.5539e-04, 0.0),
    14: (4.6052, -2.4193e-02, -1.7115e-02, 1.124e-03, 0.0, 0.0),
    15: (-36.383, 5.0739e-02, -3.1571e-02, 4.9303e-03, -1.8658e-04, 0.0),
    16: (0.099, -9.6163e-02, -1.5918e-03, 3.5869e-03, -3.4109e-04, 0.0),
    17: (-5.7615, -2.784e-02, 2.0935e-03, -5.2747e-05, -3.5246e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627607B2/embodiment-4")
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
