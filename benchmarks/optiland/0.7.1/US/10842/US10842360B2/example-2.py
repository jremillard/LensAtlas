"""US10842360B2/example-2: camera lens, 10 elements, 1.451 mm. Optiland 0.7.1.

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
EPD = 1.451 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (3.2321, 0.4171, (1.88815, 40.76)),  # 1
    (1.2533, 0.8296, None),
    (-9.4906, 0.6585, (1.88815, 40.76)),
    (5.6876, 0.6453, (1.81264, 25.42)),
    (-7.4996, 0.81862, None),  # 5
    (INF, 0.3, (1.523, 65.13)),
    (INF, 0.0381, None),
    (INF, 0.0, None),  # 8: stop
    (INF, 0.4172, (1.65425, 58.55)),
    (-24.891, 0.54828, None),  # 10
    (-15.0, 0.4, (1.85694, 30.05)),
    (2.8146, 1.0659, (1.82017, 46.62)),
    (-3.1609, 0.088, None),
    (10.5207, 1.0119, (1.69401, 54.82)),
    (4.2838, 1.2275, (1.85646, 40.78)),  # 15
    (-9.3472, 0.1, None),
    (5.6938, 0.8964, (1.6052, 65.44)),
    (-3.0462, 0.7121, (1.86784, 22.73)),
    (17.1028, 1.1554, None),
    (INF, 0.5, (1.51825, 64.14)),  # 20
    (INF, 0.4, (1.507, 63.26)),
    (INF, 0.0045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.00208993267, 9.74800028e-03, 9.85707847e-04, -5.13568231e-05),
    2: (-0.00335531252, 7.48405269e-03, -1.062833e-04, 4.94990559e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10842360B2/example-2")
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
