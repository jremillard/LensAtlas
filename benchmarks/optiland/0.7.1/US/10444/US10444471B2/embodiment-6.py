"""US10444471B2/embodiment-6: miniature camera lens, 7 elements, 4.53 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.53 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.292, None),  # 1: stop
    (2.522, 0.229, (1.582, 30.2)),
    (2.521, 0.105, None),
    (3.18, 0.614, (1.544, 56)),
    (-22.711, 0.044, None),  # 5
    (2.605, 0.2, (1.669, 19.5)),
    (1.853, 0.633, None),
    (15.044, 1.147, (1.544, 56)),
    (-3.455, 0.108, None),
    (-1.673, 0.323, (1.669, 19.5)),  # 10
    (-5.536, 0.064, None),
    (2.338, 0.55, (1.639, 23.2)),
    (-25.456, 0.929, None),
    (4.06, 0.5, (1.582, 30.2)),
    (1.453, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.7427, 6.0629e-03, 3.7462e-03, -5.3937e-03, 4.169e-04, 8.5467e-04, -6.893e-06, -7.1609e-05),
    3: (-8.4774, -1.5499e-02, 1.8304e-03, -7.1907e-03, 5.0022e-03, 6.8144e-04, -6.3557e-04, 4.6798e-05),
    4: (-0.25134, -3.6893e-02, 1.7389e-02, -1.8146e-02, 1.1557e-02, -7.9283e-04, -1.2863e-03, 2.8253e-04),
    5: (-90.0, 2.1249e-02, -1.703e-02, 5.1627e-03, -6.9868e-03, 5.6842e-03, -2.0694e-03, 2.8336e-04),
    6: (-1.0616, -8.4579e-02, 5.6666e-02, -6.1805e-02, 3.7459e-02, -1.3261e-02, 2.8051e-03, -2.6506e-04),
    7: (-2.4155, -7.4544e-02, 7.0694e-02, -6.3486e-02, 3.6112e-02, -1.1938e-02, 2.1984e-03, -1.7358e-04),
    8: (64.008, -1.6915e-02, 8.563e-03, -9.015e-03, 6.3347e-03, -2.6787e-03, 5.7541e-04, -5.7384e-05),
    9: (-0.98254, -6.9941e-02, 1.2947e-01, -1.3137e-01, 7.1364e-02, -2.1456e-02, 3.3613e-03, -2.156e-04),
    10: (-1.5722, 8.8835e-02, -8.4325e-04, -5.3588e-02, 4.0148e-02, -1.377e-02, 2.3186e-03, -1.5393e-04),
    11: (3.7469, 2.9536e-02, -4.1317e-02, 2.3746e-02, -7.9963e-03, 1.5473e-03, -1.6526e-04, 7.963e-06),
    12: (-4.1048, -2.0735e-02, 4.7411e-03, -5.7311e-03, 7.2394e-04, 3.5927e-04, -1.2389e-04, 1.0875e-05),
    13: (43.474, 5.8403e-02, -3.9546e-02, 9.829e-03, -2.042e-03, 4.2075e-04, -5.079e-05, 2.355e-06),
    14: (-90.0, -1.1075e-01, 7.3162e-03, 4.7709e-03, -1.1354e-03, 1.1136e-04, -5.4136e-06, 1.0991e-07),
    15: (-6.6276, -5.3289e-02, 1.1608e-02, -1.3835e-03, 9.6077e-05, -4.4322e-06, 1.464e-07, -2.7685e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10444471B2/embodiment-6")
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
