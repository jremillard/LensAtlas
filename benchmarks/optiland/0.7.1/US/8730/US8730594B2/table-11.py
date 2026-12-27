"""US8730594B2/table-11: miniature camera lens, 4 elements, 3.604 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.604 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.490339, 0.6614, (1.534622, 56.1603)),
    (-2.324958, 0.03, None),
    (-4.042434, 0.3, (1.583716, 30.1305)),
    (2.201408, 0.701, None),  # 5
    (-1.583639, 0.5085, (1.544135, 55.9763)),
    (-0.751247, 0.1164, None),
    (-42.74573, 0.4374, (1.534622, 56.1603)),
    (1.271466, 0.3, None),
    (INF, 0.3, (1.516798, 64.1983)),  # 10
    (INF, 0.2, None),
    (INF, 0.4, (1.516798, 64.1983)),
    (INF, 0.4494938, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.3658e-02, 4.84639e-02, -2.25074e-01, 2.707781e-01, -4.33202e-01, 2.50519e-01, 0.0),
    3: (0.0, 3.284626e-01, -9.13849e-01, 1.0778441e+00, -9.85615e-01, 7.073337e-01, 0.0, 0.0),
    4: (0.0, 3.446185e-01, -8.51097e-01, 4.262523e-01, 9.950231e-01, -1.007192e+00, 3.421772e-01, 0.0),
    5: (0.0, 6.52949e-02, -5.086e-02, -1.46686e-01, 4.46358e-01, 5.34493e-02, -4.72957e-01, 1.83748e-01),
    6: (0.0, -1.88147e-01, 3.436735e-01, -3.35366e-01, 6.48112e-02, 4.677363e-01, -4.15341e-01, 0.0),
    7: (-0.988826, 2.827855e-01, -3.9066e-01, 3.75454e-01, -7.3769e-02, -6.741e-03, -7.921e-03, 0.0),
    8: (0.0, -1.5208e-02, -4.987e-03, 3.9201e-03, -6.52e-04, 0.0, 0.0, 0.0),
    9: (-10.47395, -1.13765e-01, 5.79687e-02, -2.7291e-02, 6.6793e-03, -7.1e-04, 0.0, 0.0),
    13: (1.0778441, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-11")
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
