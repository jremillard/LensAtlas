"""US10649179B2/embodiment-2: wide-angle lens, 6 elements, 1.84 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.84 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.431, 0.28, (1.515, 56.5)),  # 1
    (1.949, 0.359, None),
    (0.959, 0.28, (1.621, 24.4)),
    (0.813, 0.284, None),
    (INF, 0.014, None),  # 5: stop
    (6.62, 0.393, (1.544, 55.9)),
    (-2.743, 0.0, None),
    (INF, 0.103, None),
    (1.71, 0.57, (1.544, 55.9)),
    (-1.809, 0.37, None),  # 10
    (-0.794, 0.27, (1.669, 19.5)),
    (-1.748, 0.034, None),
    (1.077, 0.923, (1.544, 55.9)),
    (1.338, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.446, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-85.869, 5.001e-01, -6.1502e-01, 4.5692e-01, -2.0411e-01, 5.0257e-02, -5.0983e-03, 0.0),
    2: (-43.64, 1.2346e+00, -1.4142e+00, 4.9472e-01, 6.3417e-01, -5.8068e-01, 1.2791e-01, 0.0),
    3: (-0.079062, -2.3787e-01, 7.2251e-01, -6.3433e+00, 1.5928e+01, -1.9213e+01, 8.0434e+00, 0.0),
    4: (-2.0225, 1.0615e-01, 2.942e+00, -2.3577e+01, 8.5504e+01, -1.1307e+02, 0.0, 0.0),
    6: (-58.844, -1.8429e-01, -1.0165e+00, 6.9893e+00, -2.7112e+01, 3.3441e+01, 0.0, 0.0),
    7: (0.54188, -1.257e+00, 3.5463e+00, -1.1745e+01, 2.4423e+01, -2.6481e+01, 0.0, 0.0),
    9: (-47.466, 1.6031e-02, -1.7501e+00, 7.4623e+00, -1.4495e+01, 1.53e+01, -7.8169e+00, 0.0),
    10: (-51.817, -8.8536e-01, 2.0689e+00, -6.1164e+00, 1.233e+01, -1.1593e+01, 3.5561e+00, 0.0),
    11: (-6.2484, 6.9812e-01, -4.3916e+00, 1.0529e+01, -1.2252e+01, 7.1449e+00, -1.8544e+00, 0.0),
    12: (-3.5885, 8.6301e-01, -2.6713e+00, 4.8803e+00, -4.8708e+00, 2.6732e+00, -7.5737e-01, 8.6168e-02),
    13: (-9.682, -1.4521e-01, 6.0843e-02, -4.867e-02, 7.0201e-02, -4.9226e-02, 1.4829e-02, -1.6026e-03),
    14: (-12.607, -4.7004e-02, 3.1913e-02, -4.2279e-02, 2.7314e-02, -9.3555e-03, 1.6571e-03, -1.2358e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-2")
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
