"""US10247922B1/embodiment-2: miniature camera lens, 7 elements, 3.915 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.915 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.253, 0.22, (1.6509, 21.52)),
    (1.002, 0.175, None),
    (1.772, 0.52, (1.5352, 56.09)),
    (10.976, 0.218, None),  # 5
    (3.848, 0.502, (1.5352, 56.09)),
    (15.707, 0.418, None),
    (-2.736, 0.564, (1.6397, 23.53)),
    (-12.182, 0.099, None),
    (-3.522, 0.442, (1.8208, 42.71)),  # 10
    (-1.28, 0.03, None),
    (5.055, 0.27, (1.5352, 56.09)),
    (2.884, 0.05, None),
    (1.887, 0.28, (1.9229, 20.88)),
    (1.144, 0.97, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8538, -4.0613e-02, -4.5535e-02, -1.5487e-02, -6.3591e-02, 6.6715e-02, 1.3598e-02, -3.6544e-02),
    3: (-1.8999, -1.2062e-02, -1.1078e-01, 1.1257e-03, -3.2804e-02, -6.4538e-02, 5.4792e-02, 1.0716e-02),
    4: (-0.70862, -2.2786e-02, -8.2985e-03, 1.2007e-01, -4.9459e-02, -1.1032e-01, 1.0744e-01, -3.0966e-03),
    5: (0.0, -1.2243e-01, 9.9472e-02, -1.1327e-02, 1.922e-01, -4.8713e-02, -9.73e-02, 1.4496e-01),
    6: (-6.46, -1.1604e-01, -4.9935e-02, 1.0935e-01, -3.1377e-02, -5.9675e-03, 1.2088e-02, 0.0),
    7: (0.0, -5.7444e-02, -7.9447e-02, 3.884e-02, -3.1356e-03, -5.5903e-03, -3.0523e-03, 0.0),
    8: (0.030025, -3.8411e-02, -8.6214e-03, 2.2921e-02, -9.8766e-03, 6.9588e-03, -2.1424e-03, 0.0),
    9: (31.258, -7.6009e-02, 4.4529e-02, -1.3145e-02, 4.5902e-03, -5.1149e-05, -2.0416e-03, 1.0462e-03),
    10: (0.095339, 1.16e-02, 2.1254e-02, -4.0098e-03, -2.2658e-03, -6.5753e-04, 1.1029e-04, 1.8248e-04),
    11: (-4.7864, -2.7731e-02, 3.9208e-02, -5.9559e-03, -6.954e-04, -1.3472e-04, 2.0732e-05, 1.2113e-05),
    12: (0.0, -2.2858e-02, 1.0792e-03, 3.2574e-04, 2.0143e-05, -9.354e-06, -5.7868e-07, 0.0),
    13: (-1.9406, -1.6467e-02, -2.6735e-03, 5.1055e-04, -8.4871e-05, -4.5583e-07, 7.1027e-07, 1.0407e-07),
    14: (-4.3436, -3.6884e-02, 3.8358e-03, -3.1365e-04, 8.8252e-06, 3.7099e-06, 9.2086e-09, -3.2261e-09),
    15: (-5.5875, -3.3788e-02, 3.3892e-03, 2.3203e-05, -1.3654e-05, -4.3003e-07, -2.3165e-08, 4.2151e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10247922B1/embodiment-2")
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
