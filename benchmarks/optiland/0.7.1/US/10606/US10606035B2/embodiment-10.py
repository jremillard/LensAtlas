"""US10606035B2/embodiment-10: miniature camera lens, 7 elements, 5.33 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.33 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.386, None),  # 1: stop
    (2.709, 0.491, (1.545, 56)),
    (5.891, 0.089, None),
    (2.531, 0.3, (1.669, 19.5)),
    (1.836, 0.476, None),  # 5
    (INF, -0.346, None),
    (3.144, 0.63, (1.544, 56)),
    (15.95, 0.657, None),
    (55.808, 0.357, (1.669, 19.5)),
    (8.157, 0.25, None),  # 10
    (-3.487, 0.562, (1.584, 28.2)),
    (-3.91, 0.03, None),
    (1.764, 0.441, (1.544, 56)),
    (2.812, 0.819, None),
    (1.754, 0.42, (1.534, 55.9)),  # 15
    (1.252, 0.9, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.57496, 5.578e-03, -6.4312e-04, -6.0604e-03, 4.8065e-03, -2.0278e-03, 2.7313e-04, 0.0, 0.0, 0.0),
    3: (-28.958, 4.9851e-02, -7.4482e-02, 6.0867e-02, -2.9352e-02, 6.9792e-03, -6.5355e-04, 0.0, 0.0, 0.0),
    4: (-13.404, 8.7403e-02, -1.3685e-01, 1.1531e-01, -5.4439e-02, 1.3415e-02, -1.3389e-03, 0.0, 0.0, 0.0),
    5: (-2.0233, -1.6264e-02, -2.5899e-02, 1.6193e-02, 2.6964e-03, -3.6892e-03, 6.0768e-04, 0.0, 0.0, 0.0),
    7: (2.1586, -2.2005e-02, 1.1079e-02, -3.5614e-02, 3.5734e-02, -1.3349e-02, 1.7721e-03, 0.0, 0.0, 0.0),
    8: (48.599, -1.6334e-02, 1.0346e-02, -1.1716e-02, 1.2123e-02, -5.1207e-03, 9.9384e-04, 0.0, 0.0, 0.0),
    9: (55.528, -9.2506e-02, 2.7995e-02, -9.2854e-02, 1.0164e-01, -5.0803e-02, 1.2239e-02, -1.1486e-03, 0.0, 0.0),
    10: (-61.099, -3.7724e-02, 3.623e-02, -6.284e-02, 3.8952e-02, -1.0683e-02, 1.0668e-03, 1.7755e-05, 0.0, 0.0),
    11: (-73.167, -9.5964e-02, 2.3555e-01, -2.4185e-01, 1.4468e-01, -5.868e-02, 1.7638e-02, -3.899e-03, 5.5235e-04, -3.6177e-05),
    12: (-67.479, -2.1191e-01, 2.0822e-01, -1.5253e-01, 8.6808e-02, -3.6499e-02, 1.0716e-02, -2.0085e-03, 2.1081e-04, -9.3392e-06),
    13: (-0.71519, -7.7249e-02, 4.4998e-02, -3.985e-02, 1.8602e-02, -5.1546e-03, 8.6017e-04, -8.253e-05, 4.0513e-06, -7.3815e-08),
    14: (-0.74585, 6.4199e-02, -6.0101e-02, 1.9908e-02, -3.8127e-03, 4.3619e-04, -2.7805e-05, 8.0902e-07, -1.4927e-08, 9.7637e-10),
    15: (-1.5084, -2.1939e-01, 1.0137e-01, -3.6815e-02, 1.0069e-02, -1.8733e-03, 2.2575e-04, -1.6844e-05, 7.0697e-07, -1.2752e-08),
    16: (-3.4812, -1.196e-01, 5.5377e-02, -2.0065e-02, 5.1213e-03, -8.8807e-04, 1.0122e-04, -7.1724e-06, 2.8417e-07, -4.7902e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-10")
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
