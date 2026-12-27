"""US10627602B2/embodiment-2: miniature camera lens, 6 elements, 4.18 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.18 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.608, None),  # 1: stop
    (1.609, 0.734, (1.544, 55.9)),
    (4.091, 0.049, None),
    (2.622, 0.23, (1.66, 20.4)),
    (2.1, 0.361, None),  # 5
    (INF, 0.068, None),
    (14.667, 0.625, (1.544, 55.9)),
    (-24.18, 0.384, None),
    (-3.287, 0.323, (1.639, 23.5)),
    (-3.241, 0.05, None),  # 10
    (2.604, 0.478, (1.544, 55.9)),
    (3.93, 0.352, None),
    (4.062, 0.363, (1.639, 23.5)),
    (1.624, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32548, 8.7418e-03, 2.2909e-02, -3.6775e-02, 4.7047e-02, -2.8494e-02, 7.8109e-03, 0.0),
    3: (-85.733, -1.1118e-01, 1.9563e-01, -1.1493e-01, -2.0338e-02, 5.9187e-02, -2.0878e-02, 0.0),
    4: (-10.494, -2.5572e-01, 4.2286e-01, -3.3258e-01, 1.0732e-01, 2.0958e-02, -1.8952e-02, 0.0),
    5: (-0.91061, -9.9412e-02, 1.4248e-01, -1.4425e-02, -4.5815e-02, 2.11e-02, 1.0007e-02, 0.0),
    7: (68.664, -5.5929e-02, 5.7066e-02, -2.6286e-01, 5.9726e-01, -7.9152e-01, 5.5153e-01, -1.589e-01),
    8: (-29.462, -2.1595e-02, -3.9179e-02, 2.8495e-02, -4.5703e-02, 3.313e-02, -1.4274e-02, 3.2197e-03),
    9: (-13.01, 3.1887e-02, -5.9307e-02, 2.0039e-02, 2.9053e-03, -9.2314e-03, -1.143e-04, 1.1347e-03),
    10: (-16.357, -1.2585e-01, 7.7446e-02, -2.5652e-02, 9.1326e-03, -2.4361e-03, 2.5444e-04, 0.0),
    11: (-1.6471, -1.3597e-01, -4.3255e-03, -1.8173e-03, 1.1002e-02, -4.2289e-03, 6.1802e-04, -3.243e-05),
    12: (-0.62649, 2.7189e-02, -1.1121e-01, 7.3519e-02, -2.7728e-02, 5.9138e-03, -6.4314e-04, 2.7497e-05),
    13: (-75.199, -2.419e-01, 1.7447e-01, -7.5364e-02, 1.9181e-02, -2.7734e-03, 2.1183e-04, -6.6741e-06),
    14: (-12.574, -1.394e-01, 7.4888e-02, -2.9357e-02, 7.5665e-03, -1.181e-03, 9.9086e-05, -3.3825e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-2")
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
