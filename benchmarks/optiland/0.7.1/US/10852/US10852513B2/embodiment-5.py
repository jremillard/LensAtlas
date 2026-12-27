"""US10852513B2/embodiment-5: miniature camera lens, 7 elements, 4.2 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.2 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.22, 0.223, (1.518, 63.5)),  # 1
    (1.967, 0.368, None),
    (INF, -0.348, None),  # 3: stop
    (2.105, 0.652, (1.58, 60)),
    (-88.847, 0.02, None),  # 5
    (4.882, 0.2, (1.66, 20.4)),
    (2.635, 0.299, None),
    (INF, 0.172, None),
    (40.986, 0.692, (1.544, 56)),
    (-13.477, 0.104, None),  # 10
    (5.302, 0.215, (1.639, 23.3)),
    (2.735, 0.275, None),
    (3.476, 0.678, (1.544, 56)),
    (-2.277, 0.693, None),
    (-1.295, 0.556, (1.544, 56)),  # 15
    (-94.518, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.114, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.3356, -1.1345e-02, -1.678e-02, 1.2248e-02, -9.6986e-04, -6.9569e-04, 0.0, 0.0, 0.0),
    2: (-1.1231, 1.7958e-01, -6.0687e-01, 6.3537e-01, -2.906e-01, 5.1565e-02, 0.0, 0.0, 0.0),
    4: (-0.64903, 1.9327e-01, -5.4247e-01, 5.7693e-01, -2.9149e-01, 6.8848e-02, -5.8392e-03, 0.0, 0.0),
    5: (90.0, 2.2674e-02, -1.9034e-02, -3.8041e-02, 6.0765e-02, -3.3834e-02, 6.0853e-03, 0.0, 0.0),
    6: (3.539, -5.0684e-02, 3.3768e-02, -2.2594e-02, 2.8853e-02, -1.5589e-02, 2.1898e-03, 0.0, 0.0),
    7: (0.082037, -7.1468e-02, 7.8262e-02, -4.1416e-02, 1.9664e-02, -3.4925e-03, 0.0, 0.0, 0.0),
    9: (75.211, -2.0049e-02, -1.4623e-02, -4.7132e-02, 8.2953e-02, -6.2951e-02, 1.675e-02, 0.0, 0.0),
    10: (-90.0, -1.0545e-01, 1.8977e-01, -3.3628e-01, 2.5881e-01, -1.0424e-01, 2.0817e-02, -1.5418e-03, 0.0),
    11: (-90.0, -3.7879e-01, 7.3265e-01, -9.8539e-01, 7.4928e-01, -3.2517e-01, 7.6734e-02, -7.6648e-03, 0.0),
    12: (-34.799, -3.1526e-01, 4.8331e-01, -5.5387e-01, 3.8201e-01, -1.5185e-01, 3.2148e-02, -2.7776e-03, 0.0),
    13: (-90.0, 3.4152e-02, -1.7188e-01, 2.549e-01, -2.3927e-01, 1.3299e-01, -4.2974e-02, 7.418e-03, -5.2393e-04),
    14: (-9.4525, -5.3366e-02, 1.9585e-02, 1.814e-02, -3.3922e-02, 1.9523e-02, -5.2589e-03, 6.8482e-04, -3.5005e-05),
    15: (-3.0867, -1.3494e-02, -1.6931e-02, 2.2061e-03, 3.8597e-03, -1.5352e-03, 2.4385e-04, -1.8264e-05, 5.352e-07),
    16: (-87.925, 4.3757e-02, -3.4982e-02, 1.2851e-02, -2.8612e-03, 3.9825e-04, -3.4022e-05, 1.6269e-06, -3.3116e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852513B2/embodiment-5")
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
