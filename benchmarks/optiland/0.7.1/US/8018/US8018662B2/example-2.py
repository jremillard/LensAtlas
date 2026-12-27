"""US8018662B2/example-2: miniature camera lens, 3 elements, 2.755 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.755 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.125, 0.435, (1.5247, 56.2)),
    (12.5, 0.4343, None),
    (-1.318, 0.28, (1.6142, 26)),
    (200.0, 0.3127, None),  # 5
    (0.746, 0.592, (1.5247, 56.2)),
    (1.151, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.4379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0891465, -1.158943e-01, 5.412113e-01, -5.39887e+00, 1.603254e+01, -2.345668e+01, 0.0, 0.0),
    3: (0.0, -4.790185e-01, 2.426647e+00, -2.200582e+01, 8.918107e+01, -1.958162e+02, 1.699995e+02, 0.0),
    4: (0.0, -1.823482e+00, 9.504319e+00, -4.451214e+01, 1.418019e+02, -2.40322e+02, 1.681818e+02, 0.0),
    5: (0.0, -2.594266e+00, 1.190408e+01, -3.898828e+01, 8.625526e+01, -1.020029e+02, 5.016222e+01, 0.0),
    6: (-4.684036, -5.101275e-01, 4.956688e-01, -4.215493e-01, 2.386715e-01, -5.101631e-02, -4.402596e-02, 2.777939e-02),
    7: (-3.506741, -3.564409e-01, 2.168872e-01, -6.727847e-02, -5.373438e-02, 6.234373e-02, -2.59722e-02, 3.851417e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8018662B2/example-2")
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
