"""US10241305B2/embodiment-8: miniature camera lens, 6 elements, 3.36 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.36 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.271, None),  # 1: stop
    (1.465, 0.452, (1.545, 56.1)),
    (4.071, 0.372, None),
    (-109.274, 0.2, (1.66, 20.4)),
    (4.058, 0.076, None),  # 5
    (3.177, 0.541, (1.544, 56)),
    (106.234, 0.116, None),
    (-8.284, 0.496, (1.66, 20.4)),
    (2.68, 0.059, None),
    (1.782, 0.575, (1.584, 28.2)),  # 10
    (-0.922, 0.139, None),
    (-5.077, 0.32, (1.584, 28.2)),
    (0.864, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.429, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28295, 2.7045e-02, 6.2663e-04, 6.0014e-02, -5.0974e-02, 3.4921e-03, -1.6514e-04, 0.0),
    3: (5.0277, -3.5085e-03, -6.5656e-02, 1.8814e-01, -3.4098e-01, 1.9616e-01, -6.8723e-02, 0.0),
    4: (90.0, -2.5054e-01, 1.1962e-01, -1.5604e-01, -1.1718e-02, 1.694e-01, -5.8324e-02, 0.0),
    5: (-49.791, -2.8095e-01, 2.0681e-01, -3.0355e-01, 3.8775e-01, -1.3503e-01, 5.9224e-02, 0.0),
    6: (-45.735, -7.0395e-02, -7.5283e-02, -7.0107e-02, 2.4679e-01, -2.2378e-01, 8.0566e-02, 0.0),
    7: (-90.0, -2.51e-01, 6.9791e-02, -2.1901e-01, 3.7093e-01, -2.8652e-01, 8.5033e-02, 0.0),
    8: (21.064, -3.8406e-01, 3.2646e-01, -7.4477e-01, 1.5573e+00, -1.6746e+00, 9.1738e-01, -2.0276e-01),
    9: (-37.015, -4.168e-01, 1.5059e-01, -4.5296e-02, 1.8699e-01, -2.2615e-01, 1.1229e-01, -2.0194e-02),
    10: (-8.2036, -2.1349e-01, 3.4767e-01, -4.2479e-01, 3.3002e-01, -2.2144e-01, 8.9776e-02, -1.3981e-02),
    11: (-7.6246, -7.6113e-02, 6.9251e-01, -9.1271e-01, 5.3847e-01, -1.6556e-01, 2.5992e-02, -1.6541e-03),
    12: (-45.348, -1.5535e-01, 3.2728e-02, 1.6378e-02, -3.8533e-04, -3.5799e-03, 1.0072e-03, -8.3078e-05),
    13: (-7.1991, -1.4022e-01, 8.5647e-02, -4.3376e-02, 1.5199e-02, -3.3397e-03, 4.0192e-04, -1.988e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-8")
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
