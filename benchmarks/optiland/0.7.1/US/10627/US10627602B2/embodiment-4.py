"""US10627602B2/embodiment-4: miniature camera lens, 6 elements, 4.26 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.595, None),  # 1: stop
    (1.646, 0.791, (1.544, 55.9)),
    (4.408, 0.077, None),
    (2.726, 0.23, (1.66, 20.4)),
    (1.999, 0.361, None),  # 5
    (INF, 0.024, None),
    (7.833, 0.469, (1.544, 55.9)),
    (-35.879, 0.461, None),
    (-3.882, 0.361, (1.639, 23.6)),
    (-3.306, 0.05, None),  # 10
    (2.603, 0.375, (1.544, 65.9)),
    (2.693, 0.394, None),
    (3.739, 0.433, (1.639, 23.5)),
    (1.725, 0.35, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.358, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.453, 1.2065e-02, 9.129e-03, -6.5641e-03, 8.3551e-03, -4.0545e-03, 1.2528e-03, 0.0),
    3: (-82.313, -5.1351e-02, 8.0844e-02, -1.7731e-02, -4.3349e-02, 4.3515e-02, -1.3391e-02, 0.0),
    4: (-7.2239, -2.1893e-01, 3.0372e-01, -1.7596e-01, 7.2076e-03, 4.7825e-02, -2.0184e-02, 0.0),
    5: (-1.1349, -1.1369e-01, 1.6132e-01, -9.6441e-03, -8.3398e-02, 6.8072e-02, -1.1031e-02, 0.0),
    7: (37.236, -5.0142e-02, -4.0854e-02, 1.5758e-01, -3.9681e-01, 5.1644e-01, -3.4881e-01, 9.5941e-02),
    8: (68.433, -3.2837e-02, -4.9693e-02, 1.0478e-01, -2.1323e-01, 2.1379e-01, -1.1271e-01, 2.4587e-02),
    9: (-47.197, -7.2612e-02, 6.1345e-02, -6.3448e-02, 3.2418e-02, -1.0193e-02, -2.0131e-03, 1.3532e-03),
    10: (-9.383, -1.0972e-01, 7.4429e-02, -2.9621e-02, 1.1844e-02, -3.1287e-03, 3.173e-04, 0.0),
    11: (-1.4024, -1.1754e-01, -1.1538e-02, 1.5926e-03, 7.9934e-03, -3.1567e-03, 4.6339e-04, -2.4647e-05),
    12: (-2.0774, -1.4646e-02, -6.9087e-02, 4.778e-02, -1.7444e-02, 3.4958e-03, -3.5083e-04, 1.3677e-05),
    13: (-37.812, -2.4874e-01, 1.7077e-01, -7.0162e-02, 1.7402e-02, -2.5059e-03, 1.9355e-04, -6.2246e-06),
    14: (-11.303, -1.4157e-01, 7.2986e-02, -2.8555e-02, 7.4078e-03, -1.1518e-03, 9.5666e-05, -3.2325e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627602B2/embodiment-4")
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
