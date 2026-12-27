"""US10852513B2/embodiment-7: miniature camera lens, 7 elements, 4.6 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.6 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.236, 0.269, (1.544, 56)),  # 1
    (3.416, 0.475, None),
    (INF, -0.372, None),  # 3: stop
    (4.053, 0.584, (1.544, 56)),
    (-492.541, 0.04, None),  # 5
    (3.341, 0.2, (1.688, 18.7)),
    (2.385, 0.372, None),
    (INF, 0.207, None),
    (-16.847, 0.53, (1.544, 56)),
    (-93.471, 0.051, None),  # 10
    (4.004, 0.242, (1.688, 18.7)),
    (3.788, 0.326, None),
    (8.707, 0.626, (1.557, 45.5)),
    (-2.36, 0.943, None),
    (-1.397, 0.545, (1.515, 56.5)),  # 15
    (-116.55, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.2159, 1.6974e-02, -4.1911e-02, 5.6155e-02, -7.9328e-02, 7.9925e-02, -5.116e-02, 1.8774e-02, -3.5622e-03, 2.695e-04),
    2: (-0.53564, 1.4599e-02, -9.3975e-02, 1.461e-01, -1.5057e-01, 1.428e-01, -9.9419e-02, 3.9549e-02, -7.9032e-03, 6.1203e-04),
    4: (4.3942, 2.7335e-02, -1.034e-01, 2.2281e-01, -3.1314e-01, 3.6087e-01, -2.8978e-01, 1.4358e-01, -3.9322e-02, 4.5887e-03),
    5: (-90.0, -7.7856e-02, 1.2437e-01, -8.4266e-02, -8.8246e-02, 2.7901e-01, -3.073e-01, 1.8369e-01, -5.8466e-02, 7.746e-03),
    6: (-6.6381, -1.1089e-01, 9.4349e-02, 1.3787e-01, -5.4719e-01, 8.2559e-01, -7.105e-01, 3.6449e-01, -1.0394e-01, 1.2614e-02),
    7: (-0.80782, -6.755e-02, -8.7915e-04, 2.3857e-01, -5.8941e-01, 8.2259e-01, -7.1424e-01, 3.8357e-01, -1.1622e-01, 1.508e-02),
    9: (90.0, -3.2108e-02, 1.0193e-01, -5.0002e-01, 1.1482e+00, -1.6127e+00, 1.4124e+00, -7.5408e-01, 2.2534e-01, -2.8807e-02),
    10: (90.0, -5.4166e-01, 1.8426e+00, -4.1317e+00, 5.8167e+00, -5.3448e+00, 3.1838e+00, -1.1791e+00, 2.4582e-01, -2.1974e-02),
    11: (-90.0, -6.229e-01, 1.8934e+00, -3.9906e+00, 5.3897e+00, -4.7798e+00, 2.7609e+00, -9.9463e-01, 2.0194e-01, -1.7577e-02),
    12: (-45.122, -3.3213e-01, 7.065e-01, -1.2208e+00, 1.3698e+00, -1.0066e+00, 4.8154e-01, -1.4402e-01, 2.4324e-02, -1.7578e-03),
    13: (16.095, -7.8881e-02, 1.0132e-01, -1.2572e-01, 7.8946e-02, -3.1058e-02, 8.5844e-03, -1.7355e-03, 2.3502e-04, -1.5182e-05),
    14: (-11.727, -7.5689e-02, 9.0225e-02, -7.3501e-02, 3.4163e-02, -1.2039e-02, 3.9587e-03, -9.6327e-04, 1.2974e-04, -7.0325e-06),
    15: (-1.8668, 6.5959e-02, -6.5108e-02, 2.1964e-02, -1.9623e-03, -4.5165e-04, 1.3617e-04, -1.4887e-05, 7.7448e-07, -1.5935e-08),
    16: (-90.0, 5.4374e-02, -4.3076e-02, 1.6793e-02, -4.1953e-03, 7.013e-04, -7.7972e-05, 5.513e-06, -2.2319e-07, 3.923e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852513B2/embodiment-7")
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
