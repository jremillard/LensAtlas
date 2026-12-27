"""US11194128B2/embodiment-6: wide-angle lens, 7 elements, 3.95 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.95 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.539, 0.443, (1.545, 56)),  # 1
    (3.653, 0.229, None),
    (96.578, 0.25, (1.669, 19.4)),
    (-118.86, -0.002, None),
    (INF, 0.227, None),  # 5: stop
    (-10.4, 0.499, (1.544, 55.9)),
    (-2.106, -0.118, None),
    (INF, 0.148, None),
    (7.956, 0.352, (1.66, 20.4)),
    (3.155, 0.384, None),  # 10
    (-21.102, 0.414, (1.582, 30.2)),
    (15.506, 0.289, None),
    (-3.327, 1.237, (1.544, 55.9)),
    (-1.0, 0.03, None),
    (2.143, 0.614, (1.582, 30.2)),  # 15
    (0.863, 1.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.346, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.73593, -6.8847e-03, -7.4203e-03, 1.4988e-03, -2.7879e-03, -1.3604e-03, 6.437e-04, 0.0, 0.0, 0.0),
    2: (6.7602, -3.1956e-02, -3.4447e-02, 3.7368e-02, -7.3305e-02, 5.3562e-02, -1.4527e-02, 0.0, 0.0, 0.0),
    3: (-48.621, -6.2672e-02, 1.7305e-02, -3.0362e-02, 5.9222e-02, -4.0071e-02, 9.3454e-03, 0.0, 0.0, 0.0),
    4: (90.0, -6.5709e-02, 1.0775e-02, 1.8125e-02, 6.8514e-03, -1.6657e-02, 5.5544e-03, 0.0, 0.0, 0.0),
    6: (43.98, -5.3429e-02, -5.0548e-02, 6.382e-02, -1.4412e-01, 1.4502e-01, -8.6545e-02, 0.0, 0.0, 0.0),
    7: (-0.59131, -3.8109e-02, -2.7005e-02, -7.9827e-03, -1.584e-02, 2.2074e-02, -1.6698e-02, 0.0, 0.0, 0.0),
    9: (-1.7516, -9.723e-02, 5.2222e-02, -1.0298e-01, 1.1945e-01, -9.5045e-02, 4.1191e-02, -7.2247e-03, 0.0, 0.0),
    10: (-10.847, -5.6134e-02, 4.177e-02, -4.7002e-02, 3.608e-02, -1.7483e-02, 4.9531e-03, -6.3844e-04, 0.0, 0.0),
    11: (59.874, -9.3749e-02, 6.4667e-02, -8.6934e-02, 7.1609e-02, -2.7194e-02, 4.8482e-03, -3.3808e-04, 0.0, 0.0),
    12: (45.532, -9.8369e-02, 7.6824e-02, -6.338e-02, 3.3212e-02, -1.3452e-02, 3.4022e-03, -3.4219e-04, 0.0, 0.0),
    13: (-1.3883, -2.777e-02, 3.5108e-02, -2.2238e-02, 3.6586e-02, -4.1202e-02, 2.2663e-02, -6.4811e-03, 9.412e-04, -5.5306e-05),
    14: (-3.7013, -1.279e-01, 9.1319e-02, -6.4558e-02, 3.6722e-02, -1.424e-02, 3.6961e-03, -6.0356e-04, 5.4927e-05, -2.1047e-06),
    15: (-0.74474, -8.7621e-02, 3.1987e-02, -1.041e-02, 2.3155e-03, -3.4475e-04, 3.3801e-05, -2.0856e-06, 7.3171e-08, -1.112e-09),
    16: (-3.7462, -2.2396e-02, 7.3185e-03, -1.9734e-03, 3.462e-04, -3.8876e-05, 2.7642e-06, -1.206e-07, 2.9618e-09, -3.1601e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194128B2/embodiment-6")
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
