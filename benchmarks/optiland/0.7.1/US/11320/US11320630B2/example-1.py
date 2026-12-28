"""US11320630B2/example-1: infrared lens, 3 elements, 3.365 mm, f/0.9618. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10  # um
STOP = 5
EPD = 3.365 / 0.9618

ROWS = [  # radius, thickness, index at the wavelength
    (20.05, 3.0, 2.585),  # 1
    (7.19, 5.27, None),
    (-16.06, 3.4, 2.585),
    (-14.04, 2.88, None),
    (INF, 0.39, None),  # 5: stop
    (31.4, 6.08, 2.585),
    (-12.6, 5.5, None),
    (INF, 1.0, 4.0031),
    (INF, 0.93, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.87634e-04, -1.7e-05, 1e-06, -2.35619e-08, -5.28028e-28),
    3: (4.95893, -7.12178e-04, -1e-05, -2.223e-07, 2.66781e-08, 0.0),
    4: (0.0, -2.63056e-04, 1.4e-05, -1e-06, 4.79774e-08, 0.0),
    6: (0.0, -2.92952e-04, 1e-06, 0.0, 0.0, 0.0),
    7: (0.0, 9.4e-05, -3e-06, 6.96572e-08, -7.50489e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11320630B2/example-1")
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
        material=IdealMaterial(glass) if glass else "air",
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
