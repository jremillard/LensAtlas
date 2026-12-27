"""US10545315B2/embodiment-2: miniature camera lens, 5 elements, 8.64 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.64 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.877, None),  # 1: stop
    (2.287, 1.3, (1.545, 56)),
    (-9.458, 0.184, None),
    (-4.406, 0.608, (1.614, 26)),
    (6.613, 0.583, None),  # 5
    (-19.608, 1.147, (1.66, 20.4)),
    (-2.649, 0.322, None),
    (-1.571, 0.35, (1.66, 20.4)),
    (-2.334, 0.661, None),
    (-2.629, 0.416, (1.584, 28.2)),  # 10
    (-6.76, 1.41, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11864, -1.3043e-03, 3.7119e-05, 5.4734e-05, -1.4204e-04, 7.647e-05, -1.419e-05, 0.0),
    3: (-28.283, 1.8347e-02, -1.0917e-02, 5.6941e-03, -1.2594e-03, -6.0769e-05, 4.4367e-05, 0.0),
    4: (4.3618, 5.8974e-02, -2.8925e-02, 1.5658e-02, -4.1953e-03, 3.2054e-04, 5.9197e-05, 0.0),
    5: (-15.721, 4.412e-02, -2.3382e-02, 8.5472e-03, 2.1054e-03, -2.5206e-03, 4.5843e-04, 0.0),
    6: (82.431, -3.2486e-02, -1.3734e-02, -4.6701e-03, 5.7307e-03, -2.465e-03, 6.4276e-05, 0.0),
    7: (-11.31, -3.8938e-02, -1.3054e-02, 1.9843e-02, -1.0895e-02, 2.9641e-03, -3.2953e-04, 0.0),
    8: (-10.146, 5.2709e-02, 9.9933e-03, -5.2207e-02, 6.3131e-02, -3.5972e-02, 1.0303e-02, -1.2101e-03),
    9: (-18.629, 8.3166e-02, -4.333e-03, -6.8813e-02, 9.3478e-02, -5.841e-02, 1.8853e-02, -2.4621e-03),
    10: (0.89187, 4.9502e-02, -8.3356e-02, 6.2984e-02, -3.1019e-02, 1.0223e-02, -1.7347e-03, 1.4443e-04),
    11: (5.2134, 1.0817e-02, -3.3438e-02, 2.4194e-02, -1.0452e-02, 2.7873e-03, -3.8778e-04, 1.7882e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-2")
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
