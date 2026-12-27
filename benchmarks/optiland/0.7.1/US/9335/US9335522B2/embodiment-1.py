"""US9335522B2/embodiment-1: wide-angle lens, 6 elements, 3.47 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.47 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (3.166, 0.387, (1.535, 55.7)),
    (10.223, 0.114, None),
    (3.294, 0.299, (1.544, 55.9)),
    (3.945, 0.278, None),  # 5
    (28.466, 0.511, (1.544, 55.9)),
    (-3.187, 0.32, None),
    (-0.961, 0.308, (1.64, 23.3)),
    (-2.952, 0.05, None),
    (2.34, 0.988, (1.53, 55.8)),  # 10
    (-4.992, 0.064, None),
    (1.14, 0.637, (1.544, 55.9)),
    (0.933, 0.9, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.276, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1137, -2.9165e-02, -1.2874e-02, -2.2034e-02, -1.9965e-02, 0.0, 0.0, 0.0),
    3: (-27.433, -1.1043e-01, -1.0301e-02, -2.7759e-02, -2.0689e-03, 0.0, 0.0, 0.0),
    4: (-9.6562, -9.3525e-02, 3.2873e-03, -4.6235e-02, 2.3713e-02, 1.0951e-08, 0.0, 0.0),
    5: (-1.1618, -7.1604e-02, -1.8194e-02, -3.0644e-02, 3.1673e-02, -1.4089e-02, 0.0, 0.0),
    6: (21.387, -5.4285e-02, -4.467e-02, 6.4197e-02, -1.1852e-01, 8.0391e-02, -1.9852e-02, 0.0),
    7: (1.194, -1.1556e-02, -4.1511e-02, 3.0992e-02, -2.5919e-02, 5.1838e-04, 3.8679e-03, 0.0),
    8: (-1.3774, 2.17e-01, -2.8958e-01, 2.9546e-01, -2.0388e-01, 7.879e-02, -1.1806e-02, 0.0),
    9: (-1.0102, -1.1563e-02, 1.4986e-02, -1.165e-02, 8.0514e-03, -2.0137e-03, 2.6949e-04, 0.0),
    10: (-12.557, 3.3795e-02, -1.2575e-02, 4.2777e-04, 1.5253e-04, -1.4303e-05, -1.9388e-07, 0.0),
    11: (0.10488, 1.1467e-01, -3.6882e-02, 4.8656e-03, -1.5172e-04, -2.2765e-05, 1.477e-06, 0.0),
    12: (-3.0593, -1.0161e-02, -1.6726e-02, 2.9674e-03, 1.9611e-04, -9.0837e-05, 8.2404e-06, -2.4714e-07),
    13: (-2.8319, -8.6363e-03, -1.2822e-02, 4.3598e-03, -6.9063e-04, 5.8808e-05, -2.5867e-06, 4.6249e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335522B2/embodiment-1")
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
