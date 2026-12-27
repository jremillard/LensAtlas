"""US9989741B1/embodiment-3: miniature camera lens, 5 elements, 9.86 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.86 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.273, None),  # 1: stop
    (4.418, 1.635, (1.545, 56)),
    (-4.865, 0.079, None),
    (-3.702, 1.712, (1.584, 28.2)),
    (-18.158, 0.101, None),  # 5
    (20.949, 1.226, (1.544, 55.9)),
    (7.693, 0.348, None),
    (2.108, 0.604, (1.544, 55.9)),
    (2.378, 0.48, None),
    (INF, 0.998, None),  # 10
    (-17.848, 0.554, (1.511, 56.8)),
    (11.44, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6998, -1.9545e-03, -4.3555e-04, -5.3752e-04, 1.6443e-04, -2.9938e-05, -3.9526e-06, 1.118e-06),
    3: (-1.6053, 1.8756e-02, -1.4278e-02, 2.0079e-03, 1.2841e-03, -7.0749e-04, 1.4406e-04, -1.1114e-05),
    4: (-0.52333, 3.7571e-02, -1.8043e-02, 4.7545e-03, 3.1635e-04, -5.3287e-04, 1.3968e-04, -1.2722e-05),
    5: (-42.313, 2.642e-02, -2.4975e-02, 1.8598e-02, -7.7099e-03, 1.6888e-03, -1.3783e-04, 9.9872e-07),
    6: (90.0, 1.1941e-02, -2.2539e-02, 1.7931e-02, -7.51e-03, 1.5041e-03, -6.2538e-05, -9.6481e-06),
    7: (-89.336, -2.5531e-02, 7.9037e-03, -2.5891e-03, 1.4749e-04, 7.1272e-05, -1.4507e-05, 1.899e-06),
    8: (-4.2921, -9.6545e-03, 2.1213e-03, -4.3511e-03, 1.6034e-03, -4.0075e-04, 2.7344e-05, 6.6885e-06),
    9: (-2.2674, -4.0731e-03, 3.9809e-04, -1.2751e-03, 3.8878e-04, 3.1635e-05, -3.5807e-05, 1.167e-05),
    11: (-48.672, -5.5752e-02, 9.2934e-03, -1.003e-03, -1.1167e-04, 1.4148e-04, -2.6936e-05, 3.3413e-06),
    12: (24.363, -5.2486e-02, 1.0007e-02, -1.7622e-03, 4.1022e-06, 8.7834e-05, -2.0259e-05, 1.5806e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989741B1/embodiment-3")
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
