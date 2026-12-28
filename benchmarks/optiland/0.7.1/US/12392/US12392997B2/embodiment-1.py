"""US12392997B2/embodiment-1: miniature camera lens, 6 elements, 3.68 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 394.0
STOP = 1
EPD = 3.68 / 2.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.129, None),  # 1: stop
    (1.613, 0.759, (1.546, 56.14)),
    (INF, 0.05, None),
    (INF, 0.25, (1.546, 56.14)),
    (7.915, 0.093, None),  # 5
    (-20.75, 0.28, (1.666, 20.37)),
    (-40.475, 0.238, None),
    (-79.355, 0.29, (1.645, 23.54)),
    (4.767, 0.192, None),
    (3.2, 0.666, (1.546, 56.14)),  # 10
    (-2.685, 0.328, None),
    (563.27, 0.326, (1.546, 56.14)),
    (1.249, 0.31, None),
    (INF, 0.21, (1.518, 64.17)),
    (INF, 0.408, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.6198, 1.1936e-01, -3.0613e-03, -5.0869e-01, 2.2954e+00, -5.3919e+00, 6.5558e+00, -3.2594e+00, 0.0, 0.0),
    3: (1.0, 3.6869e-02, -5.125e-01, 4.5843e+00, -2.4375e+01, 7.5584e+01, -1.4024e+02, 1.5505e+02, -9.4868e+01, 2.4857e+01),
    4: (1.0, 3.2258e-02, -1.9135e-01, 8.1092e-02, 8.242e+00, -6.1183e+01, 1.9924e+02, -3.3615e+02, 2.8764e+02, -9.8988e+01),
    5: (-50.0, -1.1334e-01, -1.4635e-01, -2.1782e+00, 1.5945e+01, -5.7803e+01, 1.1705e+02, -1.2117e+02, 4.9545e+01, 0.0),
    6: (30.0, -4.2808e-02, -4.1251e-01, -3.6638e-01, 7.6378e+00, -2.9619e+01, 6.1589e+01, -6.4964e+01, 2.677e+01, 0.0),
    7: (-50.0, 1.097e-01, -2.6859e-01, 6.1508e-01, -4.5595e-01, 1.7876e-01, -4.2137e-02, 0.0, 0.0, 0.0),
    8: (50.0, -1.2951e-01, 4.8684e-01, -2.2834e+00, 7.8221e+00, -1.7576e+01, 2.5309e+01, -2.2717e+01, 1.1575e+01, -2.5654e+00),
    9: (-19.99, -2.4089e-01, 2.6803e-01, -2.7059e-01, 2.4577e-01, -7.8124e-02, -1.2314e-01, 1.4792e-01, -6.2327e-02, 9.5591e-03),
    10: (-11.302, -6.4338e-03, -2.317e-01, 5.203e-01, -7.4016e-01, 6.7761e-01, -3.9778e-01, 1.4105e-01, -2.697e-02, 2.1132e-03),
    11: (-37.576, 1.1234e-02, -4.248e-02, 4.7069e-02, -9.0827e-03, -1.5733e-02, 1.1829e-02, -3.5652e-03, 5.0866e-04, -2.8226e-05),
    12: (-15.017, -3.9618e-01, 2.195e-01, -3.3018e-02, -7.2916e-03, 2.5762e-03, 8.0434e-05, -1.2311e-04, 1.8116e-05, -8.7338e-07),
    13: (-7.9842, -2.2194e-01, 1.7054e-01, -9.9184e-02, 4.2828e-02, -1.3315e-02, 2.7878e-03, -3.6474e-04, 2.6738e-05, -8.3712e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12392997B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
