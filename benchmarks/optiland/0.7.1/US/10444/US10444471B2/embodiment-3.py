"""US10444471B2/embodiment-3: miniature camera lens, 7 elements, 3.85 mm, f/1.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.85 / 1.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.583, None),  # 1: stop
    (2.049, 0.699, (1.545, 56)),
    (5.58, 0.05, None),
    (2.882, 0.21, (1.614, 26)),
    (2.581, 0.453, None),  # 5
    (9.261, 0.212, (1.669, 19.5)),
    (3.607, 0.031, None),
    (5.559, 0.645, (1.544, 56)),
    (-5.112, 0.494, None),
    (-4.695, 0.247, (1.582, 30.2)),  # 10
    (-2.14, 0.021, None),
    (200.0, 0.696, (1.642, 22.5)),
    (22.262, 0.646, None),
    (7.431, 0.343, (1.582, 30.2)),
    (1.466, 0.35, None),  # 15
    (INF, 0.08, (1.517, 64.2)),
    (INF, 0.075, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.30581, -8.6911e-04, -9.6831e-03, 2.0793e-02, -2.2514e-02, 1.2653e-02, -3.3261e-03, 2.9963e-04),
    3: (-89.967, -9.4735e-02, 2.004e-01, -1.9109e-01, 9.761e-02, -1.8309e-02, -4.0661e-03, 1.6598e-03),
    4: (-17.945, -1.4072e-01, 2.5309e-01, -2.094e-01, 8.775e-02, -5.0219e-03, -1.0654e-02, 3.1285e-03),
    5: (-10.571, -1.2478e-02, -1.4326e-02, 1.4108e-01, -1.9071e-01, 1.0011e-01, -1.2727e-02, -4.5458e-03),
    6: (-60.311, -1.3906e-01, 8.0068e-02, -1.1697e-01, 9.3628e-02, -4.1704e-02, 5.813e-03, 0.0),
    7: (-45.124, -7.9871e-02, 8.1382e-02, -1.1291e-01, 6.5586e-02, -1.2374e-02, 0.0, 0.0),
    8: (-76.239, -4.3581e-02, 1.0314e-01, -1.2775e-01, 6.2996e-02, -9.949e-03, 0.0, 0.0),
    9: (-51.488, -1.0906e-01, 6.4584e-02, -6.7149e-02, 5.1154e-02, -2.492e-02, 5.4448e-03, 0.0),
    10: (5.3301, -2.2086e-01, 2.2497e-01, -1.9005e-01, 1.1218e-01, -3.2196e-02, 3.4073e-03, 0.0),
    11: (-1.0003, -7.0282e-02, 6.6057e-02, -8.2504e-02, 7.2161e-02, -2.7345e-02, 4.5134e-03, -2.6595e-04),
    12: (90.0, 1.1822e-01, -1.4517e-01, 7.5047e-02, -2.2009e-02, 3.057e-03, -1.5422e-04, 0.0),
    13: (89.996, 5.6715e-02, -5.5602e-02, 1.0734e-02, 2.4406e-03, -1.9178e-03, 3.9658e-04, -2.7408e-05),
    14: (-29.821, -2.5432e-01, 1.9065e-01, -1.074e-01, 3.3984e-02, -5.7295e-03, 4.8978e-04, -1.6816e-05),
    15: (-6.6546, -1.1058e-01, 6.6752e-02, -2.6449e-02, 5.9537e-03, -7.3811e-04, 4.7009e-05, -1.2022e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-3")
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
