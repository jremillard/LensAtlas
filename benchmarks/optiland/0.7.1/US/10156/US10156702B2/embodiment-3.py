"""US10156702B2/embodiment-3: miniature camera lens, 6 elements, 4.02 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.02 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58, None),  # 1: stop
    (1.542, 0.665, (1.544, 55.9)),
    (3.631, 0.132, None),
    (2.991, 0.23, (1.66, 20.4)),
    (2.148, 0.361, None),  # 5
    (INF, -0.046, None),
    (4.612, 0.419, (1.544, 55.9)),
    (22.996, 0.48, None),
    (-13.211, 0.3, (1.66, 20.4)),
    (6.584, 0.113, None),  # 10
    (1.598, 0.377, (1.66, 20.4)),
    (5.124, 0.406, None),
    (-11.749, 0.351, (1.639, 23.5)),
    (2.724, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.23988, -9.6663e-03, -8.5752e-03, 2.0593e-02, -2.916e-02, 1.6102e-02, -2.7991e-03, 0.0),
    3: (-40.93, -2.3974e-02, -2.8101e-03, 1.1219e-01, -1.7879e-01, 1.3686e-01, -4.1369e-02, 0.0),
    4: (-20.301, -1.8173e-01, 1.7703e-01, 1.0075e-01, -3.0169e-01, 2.4022e-01, -7.4969e-02, 0.0),
    5: (-1.3195, -1.7315e-01, 2.1024e-01, 1.251e-01, -3.6652e-01, 3.2194e-01, -1.0069e-01, 0.0),
    7: (-25.213, -2.6954e-02, -2.3443e-02, 5.3246e-02, -7.4006e-02, 6.1226e-02, -1.5944e-02, 0.0),
    8: (41.433, -4.5946e-02, 3.3645e-02, -1.7812e-01, 2.8819e-01, -2.632e-01, 1.2124e-01, -1.9777e-02),
    9: (61.229, -6.6272e-02, 5.8898e-02, 1.0866e-02, -2.29e-01, 2.9413e-01, -1.6198e-01, 3.3102e-02),
    10: (-7.221, -3.7755e-01, 3.4452e-01, -2.3962e-01, 9.6427e-02, -1.4462e-02, -1.6999e-03, 5.3708e-04),
    11: (-6.0032, -5.8112e-02, -1.4499e-01, -3.6988e-03, 1.2861e-01, -9.1209e-02, 2.5366e-02, -2.5309e-03),
    12: (-74.142, 1.9578e-01, -4.8941e-01, 3.7281e-01, -1.4638e-01, 3.0832e-02, -3.2391e-03, 1.3076e-04),
    13: (19.209, -3.5162e-01, 2.053e-01, -5.1698e-02, 5.9119e-03, -9.1996e-05, -3.9521e-05, 2.5565e-06),
    14: (-1.3848, -3.432e-01, 2.3404e-01, -9.5303e-02, 2.315e-02, -3.2854e-03, 2.5079e-04, -7.9366e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10156702B2/embodiment-3")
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
