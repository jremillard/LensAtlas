"""US11385442B2/embodiment-8: miniature camera lens, 7 elements, 3.22 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.22 / 1.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.156, 0.24, (1.583, 30.2)),  # 1
    (-4.546, 0.05, None),
    (2.674, 0.396, (1.544, 55.9)),
    (2.29, 0.134, None),
    (INF, 0.053, None),  # 5: stop
    (2.318, 0.664, (1.544, 55.9)),
    (-3.75, 0.08, None),
    (15.564, 0.25, (1.671, 19.5)),
    (3.292, 0.443, None),
    (3.27, 0.21, (1.66, 20.3)),  # 10
    (2.551, 0.254, None),
    (-68.496, 0.998, (1.544, 55.9)),
    (-0.793, 0.173, None),
    (4.968, 0.3, (1.534, 55.9)),
    (0.659, 0.55, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-44.464, -6.6675e-03, 1.3846e-02, -7.8574e-03, 3.1524e-03, -4.1197e-04, 0.0, 0.0),
    2: (-34.079, 7.1805e-03, 3.9042e-04, 2.467e-03, 2.6489e-04, -6.2105e-04, 4.2986e-04, 0.0),
    3: (-5.6799, -5.673e-02, 2.2006e-02, -2.4505e-02, 1.5562e-02, -3.9876e-05, 0.0, 0.0),
    4: (-3.1829, -1.0803e-01, 4.1844e-03, -1.463e-02, 2.9005e-02, 9.1041e-07, 0.0, 0.0),
    6: (-6.3728, 1.0072e-02, -8.7979e-02, -1.2265e-03, 1.0936e-02, 1.4948e-04, 0.0, 0.0),
    7: (-50.0, -9.1835e-03, -2.1616e-01, 1.8827e-01, -6.3969e-02, 1.5459e-06, 0.0, 0.0),
    8: (-12.673, 1.399e-01, -3.9324e-01, 4.5315e-01, -2.2337e-01, 3.9928e-02, -1.3746e-05, 0.0),
    9: (3.9912, 2.2264e-02, -1.1635e-01, 1.2931e-01, -5.536e-02, 6.875e-03, -2.4738e-05, 0.0),
    10: (-38.583, -7.2648e-02, -1.4065e-02, -4.0272e-02, 4.842e-02, -7.3146e-03, -1.7275e-03, 0.0),
    11: (-21.011, -6.0025e-02, 5.324e-03, -2.91e-02, 2.7455e-03, 2.1694e-02, -1.0356e-02, 1.2731e-03),
    12: (14.223, -3.6452e-02, 3.6368e-02, -1.1184e-02, -4.8605e-02, 4.5093e-02, -1.3903e-02, 1.433e-03),
    13: (-5.4777, -2.1838e-01, 3.1108e-01, -3.5323e-01, 2.5986e-01, -1.1774e-01, 2.9374e-02, -2.9883e-03),
    14: (-10.264, -1.3745e-01, 3.414e-02, -6.4597e-03, 2.0447e-03, -4.7878e-04, 5.4073e-05, -2.3521e-06),
    15: (-4.3677, -6.8659e-02, 2.1865e-02, -4.672e-03, 5.1961e-04, -3.1214e-05, 1.5541e-06, -8.6922e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11385442B2/embodiment-8")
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
