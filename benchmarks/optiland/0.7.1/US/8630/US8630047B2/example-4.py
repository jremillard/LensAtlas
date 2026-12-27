"""US8630047B2/example-4: miniature camera lens, 3 elements, 2.85 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.006, 0.468, (1.5251, 56)),
    (3.705, 0.493, None),
    (-2.996, 0.29, (1.6142, 26)),
    (42.855, 0.301, None),  # 5
    (1.491, 0.798, (1.5251, 56)),
    (1.585, 0.1, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.191e-02, -2.284e-01, 7.89e-01, -1.164e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.31e-02, -3.523e-01, 1.107e+00, -2.755e+00, 2.303e+00, -2.768e+00, 0.0),
    4: (0.0, -7.447e-01, -2.7e-01, 1.437e+01, -7.679e+01, 1.709e+02, -1.35e+02, -2.604e+01),
    5: (0.0, -1.217e+00, 2.922e+00, -3.628e+00, -8.85e-01, 9.65e+00, -7.188e+00, -4.541e-02),
    6: (-13.86, -4.643e-01, 1.032e-01, -3.742e-02, 3.7e-03, 6.688e-03, 1.137e-02, 2.661e-02),
    7: (0.0, -3.548e-01, 7.583e-02, 1.624e-02, -3.585e-02, -1.212e-03, 1.097e-02, -3.207e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8630047B2/example-4")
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
