"""US9405100B2/embodiment-10: miniature camera lens, 6 elements, 3.59 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.217, None),  # 1: stop
    (1.555, 0.434, (1.544, 55.9)),
    (25.036, 0.159, None),
    (-8.152, 0.25, (1.65, 21.4)),
    (7.921, 0.252, None),  # 5
    (6.513, 0.408, (1.544, 55.9)),
    (8.787, 0.259, None),
    (-3.391, 0.51, (1.544, 55.9)),
    (-1.125, 0.159, None),
    (-2.52, 0.601, (1.544, 55.9)),  # 10
    (-6.969, 0.15, None),
    (2.819, 0.552, (1.614, 25.6)),
    (1.156, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.25, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11562, 6.1168e-03, 4.8562e-02, 5.7173e-02, -4.8003e-01, 9.3889e-01, -6.4751e-01, 0.0),
    3: (44.393, 3.6207e-03, 8.4346e-02, -3.2403e-01, 6.8018e-01, -8.8725e-01, 2.6447e-01, 0.0),
    4: (-0.99274, -5.21e-03, 2.8445e-01, -1.017e+00, 2.1072e+00, -2.6876e+00, 1.2659e+00, 0.0),
    5: (-16.521, -5.0513e-02, 4.3775e-01, -1.0549e+00, 1.7532e+00, -1.7284e+00, 7.3759e-01, 0.0),
    6: (-17.908, -2.4346e-01, 2.4538e-01, -4.7435e-01, 6.4246e-01, -4.8003e-01, 1.5835e-01, 0.0),
    7: (0.90788, -1.4692e-01, -2.8027e-02, 3.451e-02, -2.2892e-03, 1.9669e-03, 0.0, 0.0),
    8: (-2.4468, -4.3481e-02, -1.0331e-01, -8.7354e-03, 2.5647e-01, -1.8137e-01, 3.5075e-02, 0.0),
    9: (-1.0234, 9.7231e-02, -1.8397e-01, 1.2484e-01, 2.3661e-02, -2.02e-02, 9.3894e-05, 0.0),
    10: (-32.379, -2.1372e-02, -1.7901e-04, 3.6449e-03, -2.7268e-03, -5.4706e-04, 0.0, 0.0),
    11: (-82.036, -1.2083e-02, -3.0074e-03, -1.3178e-03, 5.0464e-04, -9.1291e-05, 0.0, 0.0),
    12: (-37.322, -1.5853e-01, -1.1837e-02, 9.9016e-02, -7.7656e-02, 2.7743e-02, -4.7398e-03, 3.146e-04),
    13: (-4.811, -1.411e-01, 7.7668e-02, -2.9445e-02, 7.2684e-03, -1.2048e-03, 1.2011e-04, -5.1835e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9405100B2/embodiment-10")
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
