"""US9864171B2/embodiment-11: miniature camera lens, 5 elements, 5.53 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.53 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.63, 0.708, (1.544, 55.9)),  # 1
    (45.16, 0.073, None),
    (INF, 0.075, None),  # 3: stop
    (6.974, 0.2, (1.65, 21.4)),
    (2.346, 0.339, None),  # 5
    (7.299, 0.602, (1.639, 23.5)),
    (10.878, 1.007, None),
    (4.137, 0.529, (1.535, 55.7)),
    (1.999, 0.238, None),
    (-17.715, 0.84, (1.639, 23.5)),  # 10
    (-45.93, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.389, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.42904, -1.3068e-03, -6.636e-03, -1.2245e-02, 8.8627e-03, -1.2206e-02, 0.0, 0.0),
    2: (-90.0, -1.0025e-01, 2.1408e-01, -2.6322e-01, 1.0487e-01, 4.5007e-03, -1.0679e-02, 0.0),
    4: (40.245, -2.7093e-01, 9.2593e-01, -1.3061e+00, 9.7801e-01, -3.6223e-01, 4.0832e-02, 0.0),
    5: (-0.4423, -2.5761e-01, 9.7135e-01, -1.3235e+00, 1.1637e+00, -4.623e-01, 0.0, 0.0),
    6: (-90.0, -1.0279e-01, 8.2084e-02, 2.9196e-01, -6.3398e-01, 6.133e-01, -2.3488e-01, 0.0),
    7: (-67.374, -6.6854e-02, 6.866e-02, 8.0625e-02, -1.6149e-01, 1.5857e-01, -6.1417e-02, 0.0),
    8: (-26.545, -1.5119e-01, -5.6017e-02, 5.1859e-02, -6.5308e-03, -1.8934e-03, 1.9689e-03, -8.3164e-04),
    9: (-3.7654, -1.3432e-01, 2.2325e-03, 4.3509e-02, -3.0644e-02, 9.9881e-03, -1.5956e-03, 9.5511e-05),
    10: (-90.0, -7.5912e-02, 9.5163e-02, -4.956e-02, 1.3138e-02, -2.0572e-03, 2.0457e-04, -1.0121e-05),
    11: (-84.0, -9.4207e-02, 6.841e-02, -2.2383e-02, 3.5797e-03, -2.6916e-04, 3.5139e-06, 7.0478e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-11")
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
