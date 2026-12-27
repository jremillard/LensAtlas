"""US8018662B2/example-3: miniature camera lens, 3 elements, 2.755 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.755 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.001, 0.435, (1.5247, 56.2)),
    (5.28, 0.4001, None),
    (-1.336, 0.28, (1.6142, 26)),
    (35.726, 0.273, None),  # 5
    (0.783, 0.592, (1.5247, 56.2)),
    (1.268, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1385921, -1.105327e-01, 4.341908e-01, -4.539008e+00, 1.358329e+01, -2.220118e+01, 0.0, 0.0),
    3: (0.0, -4.750056e-01, 2.515805e+00, -2.200691e+01, 8.149431e+01, -1.689783e+02, 1.35545e+02, 0.0),
    4: (0.0, -1.889448e+00, 9.971419e+00, -5.14465e+01, 1.72727e+02, -3.092295e+02, 2.261174e+02, 0.0),
    5: (0.0, -2.682545e+00, 1.226094e+01, -3.987432e+01, 8.895554e+01, -1.046861e+02, 5.158349e+01, 0.0),
    6: (-5.613991, -5.825126e-01, 4.770209e-01, -2.430452e-01, 1.108924e-01, -3.246531e-02, 3.111906e-02, -1.768331e-02),
    7: (-2.130209, -4.614729e-01, 2.65365e-01, -5.695514e-02, -7.639584e-02, 6.733014e-02, -2.054796e-02, 2.128754e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8018662B2/example-3")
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
