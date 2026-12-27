"""US11249282B2/embodiment-3: miniature camera lens, 7 elements, 4.3 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.548, None),  # 1: stop
    (1.844, 0.792, (1.545, 56.1)),
    (9.293, 0.03, None),
    (4.359, 0.22, (1.669, 19.5)),
    (2.677, 0.275, None),  # 5
    (INF, 0.083, None),
    (27.418, 0.386, (1.544, 56)),
    (-162.47, 0.134, None),
    (6.719, 0.28, (1.669, 19.5)),
    (5.697, 0.328, None),  # 10
    (20.122, 0.399, (1.566, 37.4)),
    (2.379, 0.109, None),
    (1.732, 0.563, (1.544, 56)),
    (-2.587, 0.411, None),
    (-4.269, 0.358, (1.534, 55.9)),  # 15
    (1.932, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.18304, 5.4817e-03, -5.5651e-03, 1.6469e-02, -1.8965e-02, 1.0402e-02, -2.5404e-03, 0.0, 0.0, 0.0),
    3: (40.381, -7.1422e-02, 1.3018e-01, -1.5666e-01, 1.0131e-01, -3.301e-02, 3.666e-03, 0.0, 0.0, 0.0),
    4: (2.7089, -1.0416e-01, 1.4825e-01, -1.524e-01, 9.55e-02, -2.399e-02, 1.2561e-03, 0.0, 0.0, 0.0),
    5: (-0.68391, -3.7841e-02, 2.2533e-02, 1.0764e-02, -2.1449e-02, 1.7188e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-98.691, -1.2777e-02, -5.7926e-02, 9.8269e-02, -1.5244e-01, 1.1161e-01, -2.7927e-02, 0.0, 0.0, 0.0),
    8: (90.0, -2.7053e-02, -1.4883e-01, 2.9311e-01, -3.5997e-01, 2.2482e-01, -5.5475e-02, 0.0, 0.0, 0.0),
    9: (-6.0427, -1.033e-01, -7.8431e-02, 6.9485e-02, -5.0076e-02, 1.3949e-02, 0.0, 0.0, 0.0, 0.0),
    10: (-11.949, -7.7113e-02, -6.6587e-03, -7.7426e-03, -8.6758e-03, 2.5882e-02, -1.9722e-02, 5.1824e-03, 0.0, 0.0),
    11: (4.9982, -1.9509e-01, 3.1342e-01, -3.5307e-01, 2.459e-01, -1.0489e-01, 2.4389e-02, -2.3159e-03, 0.0, 0.0),
    12: (-14.278, -3.645e-01, 2.8978e-01, -1.8793e-01, 8.4904e-02, -2.1705e-02, 2.801e-03, -1.45e-04, 0.0, 0.0),
    13: (-4.946, -8.0029e-02, 4.6355e-02, -1.7498e-02, -1.987e-02, 1.5153e-02, -3.9168e-03, 4.4702e-04, -1.9118e-05, 0.0),
    14: (-12.716, 1.4125e-01, -5.3455e-02, -1.4301e-02, 7.9475e-03, 4.3603e-04, -6.7431e-04, 1.164e-04, -6.3588e-06, 0.0),
    15: (0.32369, -1.6042e-01, 6.7947e-02, -5.0979e-03, -1.8656e-03, 3.4917e-04, 1.3763e-05, -8.7189e-06, 8.4136e-07, -2.7006e-08),
    16: (-11.395, -1.2745e-01, 7.6868e-02, -3.4696e-02, 1.1213e-02, -2.4676e-03, 3.5053e-04, -3.0261e-05, 1.4321e-06, -2.8332e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249282B2/embodiment-3")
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
