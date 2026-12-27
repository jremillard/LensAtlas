"""US10914919B2/embodiment-3: miniature camera lens, 7 elements, 5.34 mm, f/1.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.34 / 1.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.872, 1.453, (1.545, 56.1)),  # 1
    (-9.961, -0.027, None),
    (INF, 0.158, None),  # 3: stop
    (6.389, 0.16, (1.669, 19.5)),
    (2.604, 0.198, None),  # 5
    (6.284, 0.2, (1.639, 23.5)),
    (2.668, 0.284, None),
    (INF, 0.2, None),
    (7.53, 0.209, (1.639, 23.5)),
    (10.691, 0.035, None),  # 10
    (16.175, 0.252, (1.688, 18.7)),
    (-34.843, 0.923, None),
    (1.807, 0.278, (1.544, 55.9)),
    (1.295, 0.372, None),
    (-7.514, 0.434, (1.688, 18.7)),  # 15
    (1506.767, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.26434, -8.3976e-04, 6.1898e-03, -4.5218e-03, 1.9111e-03, -3.1078e-04, 0.0, 0.0),
    2: (-29.352, 1.0369e-02, 2.8225e-02, -3.5181e-02, 1.8282e-02, -4.6417e-03, 4.6995e-04, 0.0),
    4: (-71.644, -1.5505e-01, 3.6473e-01, -4.1179e-01, 2.5919e-01, -8.3809e-02, 1.0942e-02, 0.0),
    5: (-13.231, -1.2761e-01, 3.7268e-01, -3.4336e-01, 1.5933e-01, -1.7819e-02, 2.8717e-14, 0.0),
    6: (8.3352, -3.4192e-02, 1.1063e-01, -3.9619e-02, -3.949e-02, 4.2484e-02, -9.0749e-03, 0.0),
    7: (3.5109, -3.3863e-02, 1.198e-02, 2.0069e-02, -6.9988e-02, 4.4332e-02, -1.4022e-02, -8.9218e-15),
    9: (-3.8499, -4.0445e-02, -2.4008e-02, -1.6321e-01, 2.3148e-03, 3.5654e-01, -3.6057e-01, 1.0703e-01),
    10: (-82.589, -1.9388e-01, 5.9439e-01, -1.1702e+00, 1.3319e+00, -9.0423e-01, 3.3385e-01, -5.0021e-02),
    11: (58.511, -2.9042e-01, 6.6115e-01, -6.281e-01, 3.3132e-01, -9.1244e-02, 9.7675e-03, 0.0),
    12: (13.297, -1.5745e-01, 2.6039e-01, -2.2245e-01, 1.4548e-01, -5.2654e-02, 7.2073e-03, 0.0),
    13: (-7.0882, -1.6283e-01, -7.4849e-02, 1.1836e-01, -5.5284e-02, 1.2766e-02, -1.4619e-03, 6.6673e-05),
    14: (-2.4303, -2.2123e-01, 6.2571e-02, 3.2161e-02, -3.8752e-02, 1.5006e-02, -2.678e-03, 1.8376e-04),
    15: (-89.897, -2.1856e-01, 3.1089e-01, -1.9935e-01, 6.8056e-02, -1.3281e-02, 1.4306e-03, -6.6487e-05),
    16: (90.0, -3.8091e-01, 4.2744e-01, -2.4527e-01, 8.1844e-02, -1.6498e-02, 1.8748e-03, -9.139e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914919B2/embodiment-3")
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
