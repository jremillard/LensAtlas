"""US11092776B2/example-7: miniature camera lens, 5 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (12.9882, 1.0, (1.713, 53.94)),
    (2.8235, 2.2109, None),
    (3.0637, 0.8, (1.544, 55.86)),
    (1.1988, 1.3276, None),  # 5
    (-7.3199, 0.8, (1.821, 24.06)),
    (-3.0703, 1.228, None),
    (INF, 0.6773, None),  # 8: stop
    (2.491, 1.4501, (1.544, 55.86)),
    (-0.8062, 0.05, None),  # 10
    (-0.7355, 0.4, (1.661, 20.37)),
    (-1.4915, 0.4299, None),
    (INF, 0.61, (1.517, 64.17)),
    (INF, 1.3525, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.0, 6.192286e-03, -1.214209e-02, 1.418989e-03, -5.399502e-05, 0.0, 0.0, 0.0),
    5: (-1.921853, 1.285674e-01, -5.864266e-02, 5.84142e-03, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 1.876056e-02, -2.015024e-03, -3.969148e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.97939e-02, -5.589227e-03, 1.657509e-03, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.675256e-02, 1.095062e-01, -2.907705e-01, 3.885304e-01, -2.892146e-01, 8.304341e-02, 0.0),
    10: (-0.9846783, 2.033247e-01, -3.524377e-02, -9.827388e-02, 5.249235e-02, 4.562422e-02, -5.270045e-02, 1.445242e-02),
    11: (-0.9507131, 2.656168e-01, -9.713389e-02, 4.875198e-02, -3.502489e-02, 3.347101e-02, -9.378168e-03, 0.0),
    12: (-0.5349122, 9.762042e-02, -2.498066e-02, 6.027896e-02, -3.937226e-02, 1.510604e-02, -1.821184e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092776B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
