"""US11668907B2/embodiment-10: miniature camera lens, 6 elements, 7.22 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.22 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.986, 1.165, (1.544, 56)),  # 1
    (-27.944, 0.031, None),
    (INF, 0.136, None),  # 3: stop
    (8.774, 0.402, (1.73, 16.5)),
    (4.259, 0.438, None),  # 5
    (15.572, 0.3, (1.534, 55.9)),
    (4.888, 0.253, None),
    (INF, 0.435, None),
    (-42.927, 0.216, (1.562, 44.6)),
    (4.249, 1.25, None),  # 10
    (-4.29, 0.611, (1.7, 17.5)),
    (-1.944, 0.067, None),
    (-1.669, 0.301, (1.544, 56)),
    (-7.318, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.123, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.51086, 3.0102e-03, -1.2586e-02, 2.4183e-02, -2.015e-02, 9.2612e-03, -2.3133e-03, 2.5038e-04, 0.0, 0.0),
    2: (-62.184, -1.8996e-01, 4.6833e-01, -5.2736e-01, 3.3986e-01, -1.2896e-01, 2.7007e-02, -2.4001e-03, 0.0, 0.0),
    4: (-36.341, -2.9766e-01, 9.2461e-01, -1.2345e+00, 9.3879e-01, -4.2318e-01, 1.0784e-01, -1.2187e-02, 0.0, 0.0),
    5: (-5.997, -1.7629e-01, 8.345e-01, -1.2359e+00, 1.0434e+00, -5.8319e-01, 2.5056e-01, -6.0974e-02, 0.0, 0.0),
    6: (90.0, 7.935e-03, 7.84e-01, -1.9906e+00, 3.05e+00, -3.0115e+00, 1.8159e+00, -5.0509e-01, 0.0, 0.0),
    7: (23.895, -3.4687e-02, 6.3513e-01, -2.0849e+00, 3.7413e+00, -4.3311e+00, 3.0319e+00, -1.0332e+00, 0.0, 0.0),
    9: (8.7811, -2.8425e-01, -7.4367e-01, 5.7199e+00, -2.2803e+01, 5.4359e+01, -7.7845e+01, 6.1365e+01, -2.0551e+01, 0.0),
    10: (-50.308, -1.7945e-01, 3.6752e-02, 2.5207e-01, -1.3105e-01, -1.1097e+00, 2.7998e+00, -2.9645e+00, 1.5165e+00, -3.0867e-01),
    11: (1.8756, -4.3067e-02, 1.5375e-01, -3.6269e-01, 4.6506e-01, -3.4344e-01, 1.5341e-01, -4.1326e-02, 6.2312e-03, -4.0636e-04),
    12: (-0.13816, 3.6442e-02, 6.7557e-03, -5.3105e-02, 5.0161e-02, -1.9545e-02, 3.5059e-03, -2.3098e-04, 0.0, 0.0),
    13: (-0.43973, 1.2386e-02, -1.3948e-01, 4.4743e-01, -5.4851e-01, 3.6308e-01, -1.4025e-01, 3.1726e-02, -3.9038e-03, 2.0181e-04),
    14: (-87.666, -2.6591e-01, 1.6111e-01, 7.6039e-02, -1.748e-01, 1.1676e-01, -4.165e-02, 8.5191e-03, -9.4057e-04, 4.3229e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-10")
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
