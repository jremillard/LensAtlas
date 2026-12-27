"""US9706093B2/embodiment-1: miniature camera lens, 7 elements, 5.19 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.19 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.47, None),  # 1: stop
    (2.35, 0.704, (1.544, 55.9)),
    (19.63, 0.056, None),
    (4.635, 0.28, (1.639, 23.5)),
    (2.601, 0.405, None),  # 5
    (5.782, 0.325, (1.544, 55.9)),
    (4.79, 0.207, None),
    (7.365, 0.709, (1.544, 55.9)),
    (-9.13, 0.095, None),
    (-2.495, 0.387, (1.639, 23.5)),  # 10
    (-3.723, 0.287, None),
    (3.351, 0.631, (1.544, 55.9)),
    (19.398, 0.814, None),
    (-98.801, 0.731, (1.535, 55.7)),
    (2.51, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21296, 9.2646e-04, -1.7176e-03, 3.9088e-03, -4.1754e-03, 2.1577e-03, -4.1047e-04, 0.0),
    3: (-86.527, -4.1334e-02, 6.459e-02, -5.3306e-02, 2.627e-02, -6.5197e-03, 5.0076e-04, 0.0),
    4: (-6.5133, -7.7191e-02, 8.8016e-02, -6.0224e-02, 2.7049e-02, -6.3011e-03, 3.7876e-04, 0.0),
    5: (-15.12, 5.1947e-02, -4.6694e-02, 5.6103e-02, -3.6019e-02, 1.3389e-02, -2.0674e-03, 0.0),
    6: (-70.244, -3.2861e-03, -1.5821e-02, 6.5798e-03, -1.2907e-03, 1.2607e-04, -1.4031e-04, 0.0),
    7: (-41.559, -2.5121e-02, -4.7742e-03, 7.7914e-04, 2.5432e-04, -2.2216e-04, 0.0, 0.0),
    8: (-90.0, -3.7711e-02, -6.1624e-03, -1.5145e-03, 4.3097e-04, 3.5475e-04, 0.0, 0.0),
    9: (24.944, -6.5636e-02, 3.0189e-02, -1.264e-02, -8.6636e-03, 1.1088e-02, -4.1288e-03, 5.257e-04),
    10: (-1.0062, 5.8191e-03, 5.3471e-02, -5.3689e-02, 2.6423e-02, -6.4021e-03, 5.4119e-04, 0.0),
    11: (-22.648, -5.5709e-02, 6.0609e-02, -3.7827e-02, 1.4415e-02, -2.9679e-03, 2.4471e-04, 0.0),
    12: (-14.368, -1.7418e-03, -7.4522e-03, 9.9732e-04, -9.6787e-04, 3.601e-04, -4.0204e-05, 0.0),
    13: (21.011, 1.3035e-03, -8.6064e-03, 2.6197e-03, -1.2475e-03, 3.0127e-04, -2.3092e-05, 0.0),
    14: (-90.0, -8.9813e-02, 8.9513e-03, 5.5542e-03, -3.0335e-03, 5.9841e-04, -4.2052e-05, 2.7771e-07),
    15: (-3.4442, -6.6083e-02, 1.9131e-02, -3.9911e-03, 5.3163e-04, -4.3138e-05, 1.9337e-06, -3.697e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-1")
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
