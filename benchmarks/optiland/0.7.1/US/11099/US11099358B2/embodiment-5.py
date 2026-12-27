"""US11099358B2/embodiment-5: wide-angle lens, 6 elements, 1.92 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.92 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.614, 0.262, (1.545, 56.1)),  # 1
    (-15.186, 0.368, None),
    (INF, 0.034, None),  # 3: stop
    (-13.818, 0.652, (1.545, 56.1)),
    (-1.212, -0.015, None),  # 5
    (INF, 0.085, None),
    (3.703, 0.205, (1.639, 23.5)),
    (1.506, 0.155, None),
    (-232.47, 1.24, (1.545, 56.1)),
    (-0.738, 0.12, None),  # 10
    (1.671, 0.204, (1.65, 21.5)),
    (1.061, 0.203, None),
    (23.224, 0.23, (1.582, 30.2)),
    (1.048, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (16.668, 3.0692e-01, -4.5888e-01, 1.2231e+00, -1.9731e+00, 1.7088e+00, -5.9055e-01, 0.0, 0.0, 0.0),
    2: (7.474, 5.5115e-01, -2.0363e+00, 1.1281e+01, -3.6869e+01, 6.7909e+01, -6.3284e+01, 2.2732e+01, 0.0, 0.0),
    4: (21.774, -2.2751e-02, -1.1043e-01, -1.6901e-01, -1.2965e+00, -8.7535e-11, 0.0, 0.0, 0.0, 0.0),
    5: (-1.6775, 1.5699e-02, -1.2671e-01, -5.9493e-01, 9.0509e-01, -8.0398e-01, 3.1247e-04, 0.0, 0.0, 0.0),
    7: (-16.969, -3.4189e-01, 6.8436e-01, -1.9825e+00, 3.0299e+00, -2.7931e+00, 1.2539e+00, -2.2572e-12, 0.0, 0.0),
    8: (-4.0177, -3.8884e-01, 8.4235e-01, -1.598e+00, 1.8564e+00, -1.2235e+00, 3.4826e-01, 1.7405e-05, 0.0, 0.0),
    9: (90.0, 3.5121e-02, 3.6806e-02, -1.4983e-01, 2.3455e-01, -2.1679e-01, 9.4519e-02, -1.2763e-02, 0.0, 0.0),
    10: (-1.2225, 1.8362e-01, -7.4792e-02, -1.8769e-01, 2.5607e-01, -1.5533e-01, 5.3323e-02, -8.0549e-03, 0.0, 0.0),
    11: (-90.475, -4.4642e-01, 1.0747e+00, -1.4619e+00, 1.008e+00, -3.8135e-01, 6.1341e-02, 1.0813e-04, 0.0, 0.0),
    12: (-24.542, -4.0186e-01, 1.0519e+00, -1.4215e+00, 1.111e+00, -5.5305e-01, 1.7967e-01, -3.6857e-02, 4.3115e-03, -2.1799e-04),
    13: (89.86, -8.2495e-02, -2.8599e-02, 6.9185e-02, -3.956e-02, 1.2138e-02, -2.1706e-03, 2.1312e-04, -8.8968e-06, 0.0),
    14: (-0.84534, -4.403e-01, 3.0696e-01, -1.7982e-01, 6.7454e-02, -1.3016e-02, 2.5405e-04, 3.7344e-04, -6.2608e-05, 3.21e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-5")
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
