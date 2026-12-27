"""US9810880B2/embodiment-8: miniature camera lens, 6 elements, 4.04 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.04 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.578, 0.489, (1.542, 62.9)),
    (6.88, 0.112, None),
    (13.909, 0.25, (1.661, 20.4)),
    (4.484, 0.35, None),  # 5
    (20.087, 0.358, (1.544, 55.9)),
    (15.334, 0.15, None),
    (4.011, 0.24, (1.614, 25.6)),
    (3.037, 0.281, None),
    (11.483, 0.63, (1.544, 55.9)),  # 10
    (-1.732, 0.567, None),
    (-3.945, 0.419, (1.544, 55.9)),
    (1.932, 0.5, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.324, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.78326, -2.7778e-02, 2.5223e-02, -7.9169e-02, 4.9813e-02, 1.2865e-02, -3.3418e-02, 0.0),
    3: (7.4092, -5.3558e-02, 1.5922e-02, 8.8256e-02, -1.7085e-01, 1.2721e-01, -3.8886e-02, 0.0),
    4: (56.895, -1.033e-01, 1.4779e-01, -5.1003e-02, -3.6139e-02, 5.1443e-02, -1.2e-02, 0.0),
    5: (-7.6502, -4.6276e-02, 1.0589e-01, 3.9333e-02, -1.5926e-01, 1.5274e-01, -2.1958e-02, 0.0),
    6: (25.727, -1.3181e-01, 5.1845e-03, -1.6873e-01, 2.3176e-01, -2.6435e-01, 1.3853e-01, 0.0),
    7: (-1.0, -2.4199e-01, 1.7466e-01, -2.5648e-01, 1.0743e-01, 1.8951e-02, -1.863e-02, 0.0),
    8: (-50.0, -3.5609e-01, 2.2333e-01, 2.9746e-02, -1.9802e-01, 1.3873e-01, -1.6209e-02, -1.1271e-02),
    9: (-6.5964, -3.5353e-01, 2.3226e-01, -7.9415e-02, 2.8174e-02, -2.0003e-02, 7.9617e-03, -6.603e-04),
    10: (-1.0602, -3.9897e-02, -1.2193e-02, -8.0425e-02, 1.3956e-01, -9.6827e-02, 3.1311e-02, -3.8706e-03),
    11: (-7.9685, -1.1091e-01, 1.5515e-01, -1.7092e-01, 1.0784e-01, -3.4676e-02, 5.3829e-03, -3.2447e-04),
    12: (-28.354, -3.199e-01, 2.5656e-01, -1.6671e-01, 7.3115e-02, -1.7951e-02, 2.235e-03, -1.1076e-04),
    13: (-15.419, -1.1843e-01, 6.3151e-02, -2.584e-02, 6.737e-03, -1.0509e-03, 8.7983e-05, -3.0117e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9810880B2/embodiment-8")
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
