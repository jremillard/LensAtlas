"""US8755132B2/example-1: camera lens, 6 elements, 17.3 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 17.3 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.585, 0.932, (1.48749, 70.23)),  # 1
    (9.004, 2.478, None),
    (18.088, 3.046, (1.834, 37.16)),
    (-18.088, 0.804, (1.57501, 41.5)),
    (47.964, 1.841, None),  # 5
    (INF, 4.212, None),  # 6: stop
    (-10.211, 0.752, (1.75211, 25.05)),
    (35.401, 4.899, (1.72916, 54.68)),
    (-10.81, 0.15, None),
    (44.588, 3.0, (1.8061, 40.88)),  # 10
    (-51.256, 17.229, None),
    (INF, 4.082, (1.51633, 64.14)),
    (INF, 0.745, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-13.0866, -4.046e-06, 9.8902e-08, 1.4424e-11),
    11: (-8.3127, -6.2139e-06, 8.9444e-08, 5.679e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8755132B2/example-1")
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
