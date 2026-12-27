"""US9733456B1/embodiment-7: miniature camera lens, 6 elements, 6.818 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.818 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (9.7612337, 0.452, (1.545, 55.96)),
    (15.56524953, 0.0, None),
    (INF, 0.202, None),
    (38.40101189, 1.235, (1.545, 55.96)),  # 5
    (-4.731878807, 0.1, None),
    (11.48102765, 0.627, (1.642, 22.46)),
    (4.258577725, 0.723, None),
    (7.994288479, 0.955, (1.545, 55.96)),
    (8.249668517, 0.801, None),  # 10
    (-7.186942508, 1.564, (1.545, 55.96)),
    (-2.000088916, 0.1, None),
    (4.961283648, 1.393, (1.584, 29.88)),
    (1.777046221, 1.248, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-51.7153, -2.921023e-03, -4.623052e-03, 2.156274e-03, -8.832241e-04, 2.243426e-04, -3.044238e-05, 1.915497e-06, 1.181646e-09),
    3: (0.0, -1.797588e-02, -4.343263e-03, 2.596561e-03, -8.451976e-04, 2.40812e-04, -4.573552e-05, 4.134817e-06, 0.0),
    5: (0.0, -1.105755e-02, -5.06764e-03, 2.857015e-03, -9.767099e-04, 2.776661e-04, -5.300764e-05, 4.328532e-06, 0.0),
    6: (0.0, -6.866117e-04, -3.175863e-03, 1.077955e-03, -2.66448e-04, 3.158591e-05, -1.360131e-06, -5.781508e-08, 0.0),
    7: (0.0, -1.21098e-02, 9.335318e-04, 1.42484e-04, -1.730491e-04, 4.061533e-05, -3.869591e-06, 1.355859e-07, 0.0),
    8: (-0.5341964, -2.006016e-02, 5.012147e-03, -1.241104e-03, 1.931034e-04, -1.885789e-05, 1.089787e-06, -2.857258e-08, 0.0),
    9: (0.0, -1.43823e-02, 1.140074e-03, -2.253642e-04, 6.843099e-05, -1.194241e-05, 1.015442e-06, -3.282291e-08, 0.0),
    10: (0.0, -1.196235e-02, 2.21584e-03, -7.384117e-04, 1.510992e-04, -1.928259e-05, 1.258158e-06, -3.132197e-08, 0.0),
    11: (-64.51209, -1.639184e-02, 7.279553e-03, -1.897811e-03, 3.159138e-04, -3.276388e-05, 1.813011e-06, -3.97153e-08, 0.0),
    12: (-1.58686, 7.722407e-03, -1.452853e-03, 4.390324e-05, 2.446461e-05, -3.403556e-06, 1.718805e-07, -2.657327e-09, 0.0),
    13: (-36.30342, 6.095921e-03, -2.640132e-03, 4.035925e-04, -4.046514e-05, 2.503356e-06, -8.494959e-08, 1.196522e-09, 0.0),
    14: (-4.415677, -3.042831e-03, 8.707052e-05, -2.737709e-06, 5.513529e-08, -8.553518e-10, 1.247019e-11, -1.845494e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-7")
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
