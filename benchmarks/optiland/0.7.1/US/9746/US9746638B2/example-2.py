"""US9746638B2/example-2: camera lens, 14 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.61822, 0.166, (1.95375, 32.32)),  # 1
    (2.51407, 0.02, None),
    (2.157, 0.052, (1.497, 81.54)),
    (0.28283, 0.241, None),
    (4.40896, 0.089, (1.755, 52.32)),  # 5
    (-0.32888, 0.033, (1.89286, 20.36)),
    (-1.02588, 0.036, None),
    (-0.31467, 0.041, (1.8, 29.84)),
    (2.78021, 0.073, (1.6516, 58.55)),
    (-0.47471, 0.011, None),  # 10
    (-1.43329, 0.047, (1.95375, 32.32)),
    (-0.46809, 0.003, None),
    (1.27109, 0.033, (1.95375, 32.32)),
    (9.80529, 0.003, None),
    (INF, 0.082, None),  # 15: stop
    (5.07225, 0.033, (1.755, 52.32)),
    (0.4545, 0.031, None),
    (-41.77007, 0.033, (1.51633, 64.06)),
    (139.47539, 0.465, None),
    (-38.15026, 0.049, (1.95375, 32.32)),  # 20
    (-0.92788, 0.003, None),
    (0.86401, 0.036, (1.90366, 31.31)),
    (1.82375, 0.013, None),
    (5.22997, 0.046, (1.95375, 32.32)),
    (-1.2536, 0.003, None),  # 25
    (-1.52673, 0.033, (1.80518, 25.42)),
    (0.82695, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (50330.526, 7.5673513e+00, 1.4506726e+01, -1.5755261e+03, 3.8046507e+04),
    19: (76940.132, 8.3136771e+00, -1.8674367e+01, 4.6999687e+01, 8.9188892e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9746638B2/example-2")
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
