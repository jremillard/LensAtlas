"""US8717688B2/embodiment-1: miniature camera lens, 5 elements, 3.04 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.132, None),  # 1: stop
    (1.362, 0.511, (1.544, 55.9)),
    (325.338, 0.218, None),
    (-1.286, 0.252, (1.64, 23.3)),
    (-3.36, 0.133, None),  # 5
    (2.03, 0.325, (1.544, 55.9)),
    (-40.316, 0.409, None),
    (-0.968, 0.327, (1.544, 55.9)),
    (-1.154, 0.233, None),
    (1.532, 0.558, (1.535, 56.3)),  # 10
    (1.038, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.328, 2.2511e-02, 1.8294e-01, -1.2247e+00, 2.9496e+00, -4.0863e+00, 1.3267e+00),
    3: (-1.0, -1.3282e-01, -2.765e-01, 2.7559e-01, -1.4279e+00, 2.204e+00, -1.1185e+00),
    4: (-2.1432, 6.0044e-02, 8.16e-02, -7.1508e-01, 9.5105e-01, 7.3476e-01, -7.7139e-01),
    5: (4.0807, 3.7575e-03, 5.7773e-01, -8.3978e-01, -7.9688e-02, 1.7537e+00, -1.2358e+00),
    6: (-11.12, -2.1144e-01, 4.3259e-01, -1.6824e+00, 4.1298e+00, -7.1344e+00, 4.1876e+00),
    7: (-20.0, -7.8272e-02, -3.622e-01, 1.1927e+00, -1.8874e+00, 9.6507e-01, 4.6798e-02),
    8: (-1.3297, 6.0388e-03, -4.1092e-01, 5.2337e-01, 9.5559e-01, -1.4911e+00, 5.0431e-01),
    9: (-2.727, -3.1369e-01, 5.5034e-01, -9.7581e-01, 1.3898e+00, -9.0385e-01, 2.0468e-01),
    10: (-16.956, -1.7264e-01, -1.5042e-04, 9.1191e-02, -8.8919e-02, 3.4931e-02, -4.7059e-03),
    11: (-4.848, -1.6786e-01, 1.3013e-01, -8.3338e-02, 3.209e-02, -7.1485e-03, 6.898e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-1")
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
