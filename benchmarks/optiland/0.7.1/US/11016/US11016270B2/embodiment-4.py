"""US11016270B2/embodiment-4: miniature camera lens, 7 elements, 4.39 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.39 / 1.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.111, 0.415, (1.549, 56)),  # 1
    (3.054, 0.333, None),
    (INF, -0.283, None),  # 3: stop
    (2.598, 0.557, (1.545, 56.1)),
    (8.361, 0.081, None),  # 5
    (5.941, 0.23, (1.669, 19.5)),
    (3.355, 0.211, None),
    (INF, 0.197, None),
    (8.765, 0.438, (1.544, 56)),
    (7.02, 0.16, None),  # 10
    (10.146, 0.285, (1.669, 19.5)),
    (6.233, 0.238, None),
    (11.786, 0.728, (1.544, 56)),
    (-1.327, 0.342, None),
    (-3.102, 0.476, (1.534, 55.9)),  # 15
    (1.799, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.10371, -6.858e-03, 8.2684e-03, -1.6881e-02, 1.4224e-02, -4.0906e-03, 0.0, 0.0, 0.0),
    2: (1.9619, -3.5619e-02, 1.2555e-02, -6.7304e-03, 1.9027e-02, -6.5724e-03, 0.0, 0.0, 0.0),
    4: (-0.67246, -1.5625e-02, -7.5342e-03, 2.5142e-02, -9.5071e-03, 3.0455e-03, -5.4797e-04, 0.0, 0.0),
    5: (11.316, -1.6818e-01, 2.2222e-01, -2.2266e-01, 1.4856e-01, -5.925e-02, 1.0322e-02, 0.0, 0.0),
    6: (-16.307, -2.3024e-01, 4.1153e-01, -3.7483e-01, 2.1537e-01, -6.8875e-02, 8.8471e-03, 0.0, 0.0),
    7: (1.4802, -1.3954e-01, 2.5553e-01, -2.0317e-01, 8.7452e-02, -1.3727e-02, 0.0, 0.0, 0.0),
    9: (-5.6064, -1.0917e-01, 2.6479e-02, -5.8588e-02, 4.9664e-02, -4.0366e-02, 1.1427e-02, 0.0, 0.0),
    10: (-55.48, -1.5077e-01, 1.0381e-01, -2.6508e-01, 3.5725e-01, -3.1224e-01, 1.5261e-01, -3.0287e-02, 0.0),
    11: (-77.572, -3.0543e-01, 2.8258e-01, -5.3709e-01, 7.2223e-01, -5.6101e-01, 2.3334e-01, -3.9746e-02, 0.0),
    12: (-77.915, -2.4527e-01, 1.9156e-01, -3.1246e-01, 3.6911e-01, -2.3011e-01, 7.0202e-02, -8.1771e-03, 0.0),
    13: (-13.596, -5.5669e-02, 7.3966e-02, -1.8955e-01, 1.9316e-01, -9.9584e-02, 2.6019e-02, -2.962e-03, 7.8399e-05),
    14: (-6.0526, -1.0392e-01, 1.6719e-01, -1.8599e-01, 1.0842e-01, -3.3202e-02, 5.346e-03, -4.0626e-04, 9.5845e-06),
    15: (-1.9603, -4.3382e-02, -2.6184e-02, 7.4958e-03, 7.6421e-03, -4.0149e-03, 7.8811e-04, -7.2112e-05, 2.5748e-06),
    16: (-10.101, -6.0019e-02, 1.589e-02, -2.8503e-03, 1.3223e-04, 6.8705e-05, -1.7773e-05, 1.7605e-06, -6.3344e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016270B2/embodiment-4")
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
