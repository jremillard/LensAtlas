"""US10842360B2/example-3: camera lens, 10 elements, 1.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 60.0
STOP = 8
EPD = 1.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (2.9263, 0.4, (1.81078, 40.88)),  # 1
    (1.2054, 0.9796, None),
    (-7.3704, 0.6415, (1.83932, 37.16)),
    (1.6853, 0.6453, (1.81264, 25.42)),
    (-6.9478, 0.21, None),  # 5
    (INF, 0.3005, (1.523, 65.13)),
    (INF, 0.035, None),
    (INF, 0.0, None),  # 8: stop
    (INF, 0.4131, (1.65425, 58.55)),
    (-164.0304, 1.1016, None),  # 10
    (-20.1282, 0.2365, (1.86784, 22.73)),
    (5.5162, 1.7651, (1.82017, 46.62)),
    (-3.6175, 0.088, None),
    (7.2261, 1.1525, (1.77621, 49.6)),
    (-2.9888, 0.9805, (1.83945, 42.73)),  # 15
    (-10.9452, 0.1, None),
    (4.2852, 1.5047, (1.51825, 64.14)),
    (-4.8107, 1.1924, (1.93429, 18.9)),
    (19.3003, 0.6302, None),
    (INF, 0.5, (1.51825, 64.14)),  # 20
    (INF, 0.4, (1.507, 63.26)),
    (INF, 0.0221, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.000465442077, 5.52805689e-03, 2.95541293e-03, -6.30538863e-05),
    2: (-0.0198036726, 7.87414302e-03, -1.01405214e-02, 1.35815047e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10842360B2/example-3")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
        material=AbbeMaterialE(*glass) if glass else "air",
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
