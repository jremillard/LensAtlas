"""US10310222B2/table-1: miniature camera lens, 6 elements, 4 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2967, None),  # 1
    (INF, -0.2967, None),  # 2: stop
    (2.2001, 0.5857, (1.545, 56)),
    (7.8533, 0.3165, None),
    (3.9452, 0.254, (1.64, 23.5)),  # 5
    (1.8392, 0.1433, None),
    (3.7628, 0.6553, (1.545, 56)),
    (-9.1748, 0.31, None),
    (-4.8096, 0.5241, (1.545, 56)),
    (9.234, 0.1, None),  # 10
    (1.4328, 0.5271, (1.545, 56)),
    (4.9841, 0.4706, None),
    (1.7349, 0.45, (1.545, 56)),
    (1.0513, 0.3034, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.6, None),
    (INF, -0.000645, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 1.94742e-03, 3.01649e-03, 7.79493e-03, -1.6173e-02, 1.51498e-02, -5.33754e-03, 0.0, 0.0, 0.0),
    4: (0.0, -3.0643e-02, 3.08167e-02, -1.92082e-02, -2.31225e-03, 1.13409e-02, -7.34768e-03, 0.0, 0.0, 0.0),
    5: (0.0, -2.34868e-01, 1.52848e-01, -5.71983e-02, -2.28201e-02, 3.238e-02, -1.47561e-02, 0.0, 0.0, 0.0),
    6: (0.0, -2.4244e-01, 1.79201e-01, -1.26144e-01, 6.61102e-02, -2.65255e-02, 4.54964e-03, 0.0, 0.0, 0.0),
    7: (0.0, -6.40257e-03, -7.56965e-03, -2.69463e-02, 3.07352e-02, -2.02858e-02, 4.61602e-03, 0.0, 0.0, 0.0),
    8: (0.0, -1.13243e-02, 2.65339e-02, -4.56762e-02, 2.14388e-02, -8.08709e-03, 1.67454e-03, 0.0, 0.0, 0.0),
    9: (0.0, -6.24328e-02, 1.07479e-01, -1.29872e-01, 9.49171e-02, -3.91544e-02, 8.339e-03, -2.96682e-04, -1.6441e-04, 0.0),
    10: (0.0, -3.558e-01, 2.75575e-01, -1.54492e-01, 5.96377e-02, -1.43857e-02, 4.49095e-03, -1.59437e-03, 2.27097e-04, 0.0),
    11: (-1.0, -1.33939e-01, 6.65563e-02, -4.72003e-02, -5.72527e-03, 2.25401e-02, -1.11988e-02, 2.26626e-03, -1.64895e-04, 0.0),
    12: (0.0, 1.76831e-01, -1.48911e-01, 2.53123e-02, 1.70834e-02, -1.1503e-02, 3.00751e-03, -3.78263e-04, 1.87296e-05, 1.19759e-08),
    13: (-1.0, -3.35772e-01, 9.43709e-02, 5.16187e-02, -7.01966e-02, 3.50377e-02, -9.52759e-03, 1.4743e-03, -1.2178e-04, 4.16141e-06),
    14: (-1.0, -4.107e-01, 2.52834e-01, -1.22801e-01, 4.26734e-02, -1.02969e-02, 1.69864e-03, -1.83493e-04, 1.16681e-05, -3.29217e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10310222B2/table-1")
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
