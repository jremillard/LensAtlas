"""US8508865B2/table-17: miniature camera lens, 4 elements, 3.853 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.853 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (1.548, 0.674, (1.544, 56.1)),
    (-6.055, 0.04, None),
    (38.941, 0.302, (1.64, 23.4)),
    (2.291, 0.797, None),  # 5
    (-1.594, 0.445, (1.544, 56.1)),
    (-0.839, 0.139, None),
    (2.917, 0.419, (1.544, 56.1)),
    (0.857, 0.5, None),
    (INF, 0.3, (1.517, 64.17)),  # 10
    (INF, 0.704, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.76636, 7.9749e-03, -1.6769e-02, -4.1295e-02, -6.3517e-03, 0.0),
    3: (-175.24, -5.8214e-02, -1.3106e-01, 1.7969e-01, -8.3389e-02, 0.0),
    4: (0.0, 7.6879e-02, -3.1725e-01, 4.9902e-01, -1.8295e-01, 0.0),
    5: (4.1313, 2.6875e-02, -1.1494e-01, 1.627e-01, -1.8652e-02, 0.0),
    6: (-1.0802, 2.7908e-02, -1.4132e-01, 8.7801e-02, -5.7981e-02, -1.2891e-02),
    7: (-3.8769, -1.1648e-01, 2.3367e-02, -2.8178e-03, 2.147e-02, -3.5467e-03),
    8: (0.15755, -2.1002e-01, 6.8239e-02, 5.9684e-03, -8.1117e-03, 1.2773e-03),
    9: (-6.4516, -1.2416e-01, 5.1364e-02, -1.6675e-02, 3.4708e-03, -3.3846e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508865B2/table-17")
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
