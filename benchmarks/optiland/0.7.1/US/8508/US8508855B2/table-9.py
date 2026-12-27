"""US8508855B2/table-9: camera lens, 6 elements, 1 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 72.0303
STOP = 1
EPD = 1 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (-0.368, 0.079, (1.5101, 56.2)),
    (0.729, 0.045, None),
    (0.746, 0.186, (1.7725, 49.6)),
    (-1.05, 0.014, None),  # 5
    (0.36, 0.195, (1.6935, 53.2)),
    (0.775, 0.101, None),
    (-0.775, 0.054, (1.8467, 23.8)),
    (0.864, 0.04, None),
    (-31.396, 0.143, (1.713, 53.9)),  # 10
    (-0.595, 0.108, None),
    (INF, 0.807, (1.5163, 64.1)),
    (INF, 0.072, None),
    (1.146, 0.18, (1.8061, 40.9)),
    (INF, 0.064, None),  # 15
    (INF, 0.108, (1.5163, 64.1)),
    (INF, 0.007328, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    2: (0.0, 4.86139e+00, 1.84013e+01, -7.80155e+01, 1.52393e+02, 5.81402e+01, -1.61795e+03, 3.99994e+03),
    3: (0.0, -4.54589e+00, 1.63763e+01, 2.08185e+01, -7.77149e+01, -1.54453e+02, -1.34723e+02, 1.44825e+03),
    6: (0.0, -2.85002e+00, 0.0, 9.60284e+00, 0.0, 1.41061e+00, 0.0, -3.05437e+02),
    7: (0.0, 2.74349e+00, 0.0, 1.98322e+01, 0.0, -1.0277e+02, 0.0, 5.92258e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508855B2/table-9")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
