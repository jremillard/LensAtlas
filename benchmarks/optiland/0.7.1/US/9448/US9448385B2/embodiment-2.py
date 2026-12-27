"""US9448385B2/embodiment-2: miniature camera lens, 6 elements, 4.27 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.27 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.354, None),  # 1: stop
    (1.7, 0.697, (1.544, 55.9)),
    (15.354, 0.052, None),
    (-14.912, 0.227, (1.639, 23.5)),
    (10.42, 0.45, None),  # 5
    (-166.234, 0.397, (1.639, 23.5)),
    (-95.455, 0.314, None),
    (-2.728, 0.703, (1.544, 55.9)),
    (-1.413, 0.05, None),
    (3.066, 0.387, (1.607, 26.6)),  # 10
    (1.967, 0.636, None),
    (10.094, 0.384, (1.535, 55.7)),
    (2.047, 0.45, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.293, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18993, -1.0782e-02, 4.1184e-02, -9.9585e-02, 1.0604e-01, -5.0413e-02, 1.853e-03, 0.0),
    3: (-13.911, -5.9204e-02, -6.7595e-02, 2.7703e-01, -3.5821e-01, 2.0114e-01, -4.3769e-02, 0.0),
    4: (-19.653, -5.2722e-02, -1.1357e-02, 3.0899e-01, -4.8586e-01, 3.2543e-01, -7.498e-02, 0.0),
    5: (-12.61, -3.2798e-03, 3.7169e-02, 7.8267e-02, -1.4778e-01, 8.011e-02, 7.495e-03, 0.0),
    6: (-1.0, -1.6197e-01, 2.374e-01, -1.0502e+00, 2.1842e+00, -2.5973e+00, 1.6141e+00, -3.9104e-01),
    7: (-1.0, -9.5365e-02, 1.2256e-01, -3.6621e-01, 5.3969e-01, -4.5467e-01, 2.0586e-01, -3.6203e-02),
    8: (-7.2267, 3.3756e-03, 4.9267e-02, -4.2879e-02, 1.4871e-02, -1.8524e-03, 0.0, 0.0),
    9: (-2.0861, 1.7205e-02, -1.1024e-02, 1.0261e-03, 1.8078e-02, -1.3555e-02, 3.6847e-03, -3.6151e-04),
    10: (-3.6875, -8.4845e-02, 2.0679e-02, -1.1316e-02, 1.9349e-03, -8.7193e-05, 0.0, 0.0),
    11: (-9.4455, -4.3336e-02, -5.0806e-04, 3.8012e-03, -3.2342e-03, 1.1377e-03, -1.6835e-04, 8.9079e-06),
    12: (-5.9716, -2.0585e-01, 8.8619e-02, -2.381e-02, 4.8739e-03, -6.9338e-04, 5.7589e-05, -2.0776e-06),
    13: (-9.252, -1.1763e-01, 5.0509e-02, -1.6696e-02, 4.03e-03, -6.1771e-04, 5.1441e-05, -1.7531e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448385B2/embodiment-2")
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
