"""US9952412B2/embodiment-1: wide-angle lens, 6 elements, 2.08 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.08 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.66, 0.459, (1.545, 56)),  # 1
    (2.959, 0.481, None),
    (-100.0, 0.444, (1.671, 19.5)),
    (28.553, 0.055, None),
    (INF, 0.028, None),  # 5: stop
    (24.094, 0.622, (1.544, 55.9)),
    (-1.594, 0.06, None),
    (1.896, 0.55, (1.544, 55.9)),
    (-2.377, 0.067, None),
    (-15.054, 0.333, (1.639, 23.5)),  # 10
    (1.871, 1.014, None),
    (2.613, 0.478, (1.671, 19.5)),
    (1.849, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.191, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.2426, 3.1862e-01, -3.1636e-01, 2.5649e-01, -1.4036e-01, 4.2315e-02, -5.1667e-03, 0.0),
    2: (-89.519, 9.5726e-01, -1.4928e+00, 2.6402e+00, -2.0236e+00, -1.2491e-01, 6.4061e-01, 0.0),
    3: (-36.365, -2.9768e-02, -4.4915e-01, 8.0357e-01, -1.8219e+00, 1.5702e+00, 0.0, 0.0),
    4: (-66.302, 1.1393e-01, -4.5821e-01, 1.2364e+00, -3.7863e+00, 6.4294e+00, 0.0, 0.0),
    6: (90.0, 1.543e-01, -6.286e-01, 1.3694e+00, -3.2234e+00, 1.973e+00, 3.1694e+00, 0.0),
    7: (1.9244, -8.5996e-01, 4.2777e+00, -1.4194e+01, 2.8213e+01, -3.0697e+01, 1.3766e+01, 0.0),
    8: (-56.603, -9.0163e-02, 6.586e-01, -2.4546e+00, 4.9e+00, -5.4773e+00, 3.2881e+00, -8.1506e-01),
    9: (-10.883, 1.3025e-01, -4.8367e-01, -3.2229e-01, 2.5431e+00, -3.6407e+00, 2.3358e+00, -5.7874e-01),
    10: (25.373, 3.0516e-01, -6.9029e-01, -2.5031e-01, 2.3564e+00, -3.2312e+00, 1.9467e+00, -4.5532e-01),
    11: (-23.742, 4.6016e-01, -9.0471e-01, 1.0889e+00, -8.399e-01, 3.9902e-01, -1.0576e-01, 1.1871e-02),
    12: (-11.654, -1.335e-01, -4.6654e-02, 9.7151e-02, -7.619e-02, 3.2345e-02, -6.7032e-03, 5.3332e-04),
    13: (-1.3661, -1.8116e-01, 3.7284e-02, 1.9318e-02, -2.1789e-02, 8.3134e-03, -1.5235e-03, 1.1242e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952412B2/embodiment-1")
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
