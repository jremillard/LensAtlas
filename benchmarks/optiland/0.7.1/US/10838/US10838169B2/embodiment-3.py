"""US10838169B2/embodiment-3: miniature camera lens, 7 elements, 6.257 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.257 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.478, None),  # 1: stop
    (3.133247792, 1.0, (1.544, 56.09)),
    (-29.18622727, 0.1, None),
    (13.56514942, 0.275, (1.544, 56.09)),
    (4.500689588, 0.025, None),  # 5
    (3.434531578, 0.736, (1.544, 56.09)),
    (18.15120713, 0.062, None),
    (10.02043639, 0.769, (1.661, 20.39)),
    (1.846692851, 0.375, None),
    (3.837222995, 0.44, (1.515, 56.55)),  # 10
    (7.053608055, 0.098, None),
    (2.650594367, 0.395, (1.661, 20.39)),
    (3.789786932, 1.075, None),
    (5.320360687, 0.688, (1.584, 29.89)),
    (3.447806829, 0.161, None),  # 15
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.9198605, 4.975445e-04, -2.191788e-03, 7.769409e-04, -3.062781e-04, 5.865475e-05, -5.90838e-06),
    3: (-16.98626, 3.731084e-02, -2.110369e-02, 4.342392e-03, -1.722479e-04, -8.251126e-05, 9.136346e-06),
    4: (27.427, 4.23265e-02, 2.715583e-03, -1.117654e-02, 4.273636e-03, -7.872032e-04, 6.014973e-05),
    5: (-38.61333, 6.15141e-03, 8.004535e-02, -7.862726e-02, 2.963007e-02, -5.139265e-03, 3.415643e-04),
    6: (-9.178131, -2.928505e-05, 7.293121e-02, -7.526724e-02, 2.964403e-02, -5.202982e-03, 3.383067e-04),
    7: (57.39133, -4.560688e-02, 7.039653e-02, -4.862859e-02, 1.571173e-02, -2.319321e-03, 1.271967e-04),
    8: (-3.487819, -1.13481e-01, 1.108751e-01, -5.797996e-02, 1.6576e-02, -2.310717e-03, 1.277043e-04),
    9: (-1.281805, -7.320248e-02, 3.192608e-02, 1.806664e-02, -2.351583e-02, 1.02371e-02, -1.4935e-03),
    10: (-0.8249022, 1.200263e-01, -1.740717e-01, 1.402847e-01, -7.533975e-02, 2.291316e-02, -2.846854e-03),
    11: (-38.53875, 1.769711e-01, -1.70271e-01, 9.231089e-02, -2.762462e-02, 2.386684e-03, 1.910397e-04),
    12: (-7.708254, -3.459088e-02, 2.76645e-02, -4.773417e-02, 4.352002e-02, -1.666755e-02, 2.152559e-03),
    13: (-28.96254, -7.440458e-02, 6.074074e-02, -5.319211e-02, 3.268823e-02, -8.808329e-03, 8.180323e-04),
    14: (-50.15481, -7.095834e-02, -1.71229e-03, 3.585368e-03, 6.121757e-04, -2.825444e-04, 2.225535e-05),
    15: (-26.30334, -3.553583e-02, -1.358331e-02, 6.585718e-03, -1.131133e-03, 7.071253e-05, 3.888315e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838169B2/embodiment-3")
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
