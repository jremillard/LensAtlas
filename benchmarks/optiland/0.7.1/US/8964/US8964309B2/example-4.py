"""US8964309B2/example-4: miniature camera lens, 5 elements, 3.16 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.16 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.624, 0.44, (1.53463, 56.22)),
    (-10.854, 0.04, None),
    (-11.704, 0.29, (1.61417, 25.64)),
    (2.607, 0.14, None),  # 5
    (2.885, 0.33, (1.53463, 56.22)),
    (15.211, 0.51, None),
    (-3.594, 0.51, (1.53463, 56.22)),
    (-0.81, 0.26, None),
    (-4.467, 0.4, (1.53463, 56.22)),  # 10
    (0.947, 0.66, None),
    (INF, 0.26, (1.51633, 64.14)),
    (INF, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.49, 4.66035e-03, -6.85006e-02, 8.45794e-02, -2.59615e-01, 0.0, 0.0),
    3: (-961.078, -1.31653e-01, 3.12074e-01, -6.87966e-01, 3.70516e-01, 0.0, 0.0),
    4: (-216.427, -1.86145e-02, 4.12857e-01, -9.29786e-01, 7.42836e-01, 0.0, 0.0),
    5: (-37.611, 1.71995e-01, 1.77317e-02, -8.71275e-02, -6.7808e-02, 1.31241e-01, 0.0),
    6: (-45.023, 9.81686e-03, -1.42942e-01, 2.61722e-01, -9.32263e-02, 0.0, 0.0),
    7: (0.372, -9.02348e-02, 7.20877e-03, -1.39391e-01, 1.90676e-01, 0.0, 0.0),
    8: (-9.757, -1.69979e-02, 1.52627e-02, -4.65208e-04, -4.84153e-02, 2.17603e-02, 0.0),
    9: (-3.523, -6.36764e-02, 8.08352e-02, 2.37013e-02, -3.1895e-02, 5.84446e-03, 0.0),
    10: (-84.623, -9.09268e-02, 3.7217e-02, -2.20901e-03, -7.61442e-04, 2.06833e-05, 1.11766e-05),
    11: (-7.295, -7.01678e-02, 2.94371e-02, -7.66693e-03, 1.01067e-03, -5.13183e-05, -4.53051e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964309B2/example-4")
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
