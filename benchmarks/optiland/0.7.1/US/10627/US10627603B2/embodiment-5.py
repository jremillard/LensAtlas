"""US10627603B2/embodiment-5: miniature camera lens, 6 elements, 7.27 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.27 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.192, 0.713, (1.544, 55.9)),  # 1
    (6.487, 0.334, None),
    (11.589, 0.502, (1.544, 55.9)),
    (-7.018, -0.047, None),
    (INF, 0.175, None),  # 5: stop
    (5.075, 0.199, (1.669, 19.5)),
    (2.352, 2.117, None),
    (15.797, 0.58, (1.634, 23.8)),
    (21.175, 0.227, None),
    (-7.244, 0.23, (1.544, 55.9)),  # 10
    (4.496, 0.402, None),
    (-31.102, 0.755, (1.669, 19.5)),
    (52.768, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.159, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.19157, -4.4023e-03, 2.1976e-04, -1.5075e-05, -8.5347e-05, 7.92e-06, 0.0, 0.0),
    2: (-15.476, -2.8399e-04, 8.3435e-03, -1.5209e-03, 3.0961e-05, -6.6665e-06, 0.0, 0.0),
    3: (43.537, 1.5146e-03, 1.6637e-02, -8.707e-03, 2.2135e-03, -4.9625e-04, -5.3163e-05, 0.0),
    4: (-15.499, 1.6284e-02, -7.0264e-03, 2.2796e-03, -1.375e-03, 7.4272e-05, 7.5927e-06, 0.0),
    6: (-89.967, -5.2917e-03, -5.9593e-02, 1.1185e-01, -8.3279e-02, 3.1658e-02, -4.7834e-03, 0.0),
    7: (-2.136, -7.9793e-02, 5.5429e-02, 1.4095e-02, -2.0701e-02, 7.8115e-03, 0.0, 0.0),
    8: (88.49, -7.5083e-02, 1.5832e-02, -2.2595e-02, 1.745e-03, 1.055e-03, 0.0, 0.0),
    9: (-90.0, -1.3382e-01, 1.0865e-01, -9.1334e-02, 4.2044e-02, -1.1077e-02, 1.5425e-03, -8.3068e-05),
    10: (12.792, -2.1521e-01, 1.1792e-01, 2.1455e-02, -5.5322e-02, 2.7684e-02, -6.305e-03, 5.5987e-04),
    11: (-2.6367, -1.0643e-01, 3.9944e-02, 2.3274e-03, -6.769e-03, 2.1939e-03, -3.0673e-04, 1.6446e-05),
    12: (-90.0, -4.3339e-02, 4.7249e-02, -3.812e-02, 1.4549e-02, -2.7916e-03, 2.6774e-04, -1.0296e-05),
    13: (-23.691, -1.8035e-01, 1.2903e-01, -5.5888e-02, 1.3633e-02, -1.862e-03, 1.3721e-04, -4.3692e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-5")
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
