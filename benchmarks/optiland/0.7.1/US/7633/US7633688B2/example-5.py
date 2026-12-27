"""US7633688B2/example-5: camera lens, 7 elements, 1.25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 1.25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.3214, 1.0, (1.7859, 44.2)),  # 1
    (4.2461, 2.405, None),
    (6.4906, 1.0, (1.62041, 60.29)),
    (2.7866, 2.2, None),
    (-14.0681, 1.0, (1.62041, 60.29)),  # 5
    (3.6367, 1.0, None),
    (10.2603, 2.3, (1.80518, 25.42)),
    (-4.8061, 1.78, None),
    (INF, 0.615, None),
    (-31.8452, 1.0, (1.78472, 25.68)),  # 10
    (2.4643, 3.5, (1.60311, 60.64)),
    (-4.0091, 0.2, None),
    (8.6154, 2.0, (1.52542, 55.78)),
    (-8.8168, 1.379, None),
    (INF, 2.081, (1.51633, 64.14)),  # 15
    (INF, 0.52, None),
    (INF, 0.52, (1.51633, 64.14)),
    (INF, 0.5, None),  # 18: stop
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (8.615, 0.0, -5.40588e-03, 1.51109e-03, -2.91534e-04),
    14: (-8.817, 0.0, -3.0806e-03, 9.16385e-05, 3.96691e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7633688B2/example-5")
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
