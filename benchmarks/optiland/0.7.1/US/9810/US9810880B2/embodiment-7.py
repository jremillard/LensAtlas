"""US9810880B2/embodiment-7: miniature camera lens, 6 elements, 4.03 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.03 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.373, None),  # 1: stop
    (1.696, 0.528, (1.544, 55.9)),
    (5.358, 0.11, None),
    (INF, -0.048, None),
    (3.05, 0.24, (1.66, 20.4)),  # 5
    (1.932, 0.28, None),
    (3.72, 0.43, (1.544, 55.9)),
    (7.551, 0.345, None),
    (2.804, 0.3, (1.639, 23.5)),
    (2.808, 0.378, None),  # 10
    (-25.34, 0.591, (1.544, 55.9)),
    (-1.415, 0.24, None),
    (-12.111, 0.351, (1.544, 55.9)),
    (1.273, 0.495, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.7838, 2.1398e-01, -2.0841e-01, 2.3213e-01, -1.9545e-01, 9.8339e-02, -2.2673e-02, 0.0),
    3: (-59.598, -8.5799e-02, 2.9063e-01, -4.9417e-01, 4.3626e-01, -1.8745e-01, 2.8855e-02, 0.0),
    5: (-38.634, -7.1594e-02, 2.5573e-01, -4.607e-01, 4.2593e-01, -1.6539e-01, 1.5121e-02, 0.0),
    6: (-1.6551, -1.1325e-01, 2.5455e-01, -3.3853e-01, 2.4411e-01, -1.8819e-02, -3.447e-02, 0.0),
    7: (-42.273, 7.2736e-02, -2.0494e-01, 4.5145e-01, -6.4439e-01, 4.6365e-01, -1.2136e-01, 0.0),
    8: (-34.517, -8.817e-02, 1.32e-01, -2.5563e-01, 2.8594e-01, -1.9992e-01, 6.464e-02, 0.0),
    9: (-26.581, -4.7039e-02, -8.9487e-02, 1.3536e-01, -1.2127e-01, 4.6343e-02, -8.755e-03, 0.0),
    10: (-23.885, -2.9111e-02, -1.1282e-01, 1.4181e-01, -9.8809e-02, 3.3764e-02, -4.0911e-03, 0.0),
    11: (-53.118, 5.2663e-02, -9.1041e-02, 1.7439e-03, 3.7025e-02, -2.9705e-02, 1.0402e-02, -1.3109e-03),
    12: (-6.2919, 6.9981e-02, -9.1373e-02, 3.4697e-02, 2.0574e-03, -4.2188e-03, 9.5847e-04, -7.138e-05),
    13: (0.39722, -1.2946e-01, -1.579e-02, 5.0207e-02, -2.0182e-02, 3.7408e-03, -3.4254e-04, 1.2533e-05),
    14: (-7.7371, -1.2055e-01, 5.5911e-02, -1.8842e-02, 4.2012e-03, -6.0856e-04, 5.1923e-05, -1.916e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9810880B2/embodiment-7")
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
