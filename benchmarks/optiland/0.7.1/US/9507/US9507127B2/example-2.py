"""US9507127B2/example-2: camera lens, 7 elements, 4.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.9171, 0.8999, (1.8348, 42.7)),  # 1
    (3.7817, 2.0863, None),
    (402.1602, 2.7, (1.6889, 31.1)),
    (-7.3284, 0.2497, None),
    (29.8443, 3.4499, (1.618, 63.3)),  # 5
    (-6.5019, 0.2, None),
    (INF, 0.7499, None),  # 7: stop
    (-8.6828, 0.7999, (1.8052, 25.4)),
    (9.3477, 0.6, None),
    (-89.1771, 2.8653, (1.6935, 53.2)),  # 10
    (-6.6544, 0.1072, None),
    (7.5575, 3.5, (1.618, 63.3)),
    (-7.2865, 1.0315, None),
    (-5.1335, 0.8502, (1.7847, 26.3)),
    (-20.0, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 3.07701, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 2.306634e-03, -2.779659e-03, 1.1546321e-03, -5.92389e-04, 7.4730944e-05, 1.0249124e-04, -4.8055549e-05, 6.3602745e-06, 0.0),
    10: (0.0, -9.4583077e-05, 7.1009942e-04, -4.1812964e-04, -6.5397848e-04, 6.1447509e-04, -1.9617303e-04, 5.8341263e-06, 3.9869439e-06, -1.9528722e-07),
    11: (0.0, 5.5794377e-03, -9.5264121e-03, 6.5158329e-03, -1.1461634e-03, -7.1763112e-04, 2.4245511e-04, 6.5090033e-05, -3.9128704e-05, 4.799481e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
