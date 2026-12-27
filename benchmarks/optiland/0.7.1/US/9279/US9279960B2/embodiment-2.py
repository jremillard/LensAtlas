"""US9279960B2/embodiment-2: miniature camera lens, 6 elements, 3.86 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.247, None),  # 1: stop
    (1.749, 0.67, (1.542, 62.9)),
    (-53.563, 0.05, None),
    (4.255, 0.22, (1.639, 23.5)),
    (2.088, 0.529, None),  # 5
    (6.965, 0.234, (1.65, 21.4)),
    (5.466, 0.26, None),
    (-5.053, 0.477, (1.544, 55.9)),
    (-6.62, 0.05, None),
    (-14.291, 0.504, (1.544, 55.9)),  # 10
    (-7.55, 0.05, None),
    (1.304, 0.8, (1.53, 55.8)),
    (1.19, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.473, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.7558, -3.063e-02, 1.9481e-02, -1.136e-01, 1.4482e-01, -1.0789e-01, 2.2528e-02, 0.0),
    3: (-1.0, -3.2164e-02, 3.5778e-02, 3.3874e-03, -1.7331e-01, 1.8059e-01, -6.0637e-02, 0.0),
    4: (-1.0, -6.5333e-02, 1.3542e-01, -2.241e-02, -2.2365e-01, 2.5345e-01, -7.8756e-02, 0.0),
    5: (-2.6405, -1.2474e-02, 8.0206e-02, 6.4539e-02, -2.1905e-01, 1.9098e-01, -4.7777e-02, 0.0),
    6: (-1.0, -9.3645e-02, -1.6681e-01, 3.7163e-01, -5.7632e-01, 4.7025e-01, -1.7632e-01, 1.962e-02),
    7: (1.0, -6.1142e-02, -1.8384e-01, 3.5694e-01, -4.1168e-01, 2.6565e-01, -8.7266e-02, 1.2793e-02),
    8: (0.51913, -1.1385e-01, 1.0791e-01, -3.9088e-02, 8.3081e-03, -5.4589e-04, -1.6071e-04, 0.0),
    9: (3.0, -1.8283e-01, 1.3917e-01, -1.4963e-01, 1.3217e-01, -5.7678e-02, 1.1907e-02, -9.6409e-04),
    10: (3.0, 2.9239e-01, -3.9498e-01, 2.8055e-01, -1.2515e-01, 2.9804e-02, -2.8058e-03, 0.0),
    11: (2.7581, 2.1255e-01, -2.0958e-01, 1.1026e-01, -3.9929e-02, 9.3291e-03, -1.2328e-03, 6.8737e-05),
    12: (-2.1789, -1.7642e-01, 2.3637e-02, 1.6388e-02, -7.2913e-03, 1.2733e-03, -1.0683e-04, 3.5595e-06),
    13: (-2.381, -1.2605e-01, 4.7793e-02, -1.3923e-02, 2.9349e-03, -3.8389e-04, 2.6875e-05, -7.6675e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9279960B2/embodiment-2")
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
