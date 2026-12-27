"""US8964309B2/example-8: miniature camera lens, 5 elements, 4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.763, 0.42, (1.53048, 55.71)),
    (-70.382, 0.18, None),
    (INF, 0.28, (1.63415, 23.96)),
    (2.44, 0.23, None),  # 5
    (2.56, 0.39, (1.53048, 55.71)),
    (10.768, 0.81, None),
    (-6.196, 0.42, (1.53048, 55.71)),
    (-1.29, 0.52, None),
    (-2.256, 0.29, (1.53048, 55.71)),  # 10
    (1.961, 0.55, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.17, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.03, -9.31991e-03, 3.12876e-02, -3.97384e-02, 7.92459e-02, 0.0, 0.0),
    3: (0.0, 1.5038e-02, 1.7057e-01, -1.63996e-01, 1.57748e-01, 0.0, 0.0),
    4: (0.0, -1.722e-02, 3.49432e-01, -3.58894e-01, 1.06514e-01, 0.0, 0.0),
    5: (-22.077, 2.899e-02, 2.381e-01, -2.11742e-01, 1.39442e-02, -2.79762e-03, 0.0),
    6: (-31.26, -1.61576e-02, -1.0553e-01, 1.52117e-01, 5.66068e-03, -4.86789e-02, 0.0),
    7: (-170.624, -9.56875e-02, 1.77768e-02, -5.06547e-02, 7.2184e-02, -1.19626e-02, 0.0),
    8: (0.0, 1.09936e-02, -3.49514e-02, 2.98815e-02, -2.1243e-02, 4.55102e-03, 0.0),
    9: (-5.24, -6.49492e-02, 7.11477e-02, -2.32922e-02, 3.82031e-03, -4.18025e-04, 0.0),
    10: (-3.19, -7.03145e-02, 2.40238e-02, 2.28365e-04, -8.24963e-04, 8.57657e-05, -2.79989e-06),
    11: (-17.47, -7.36295e-02, 2.72187e-02, -8.6503e-03, 1.73042e-03, -2.097e-04, 1.08011e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964309B2/example-8")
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
