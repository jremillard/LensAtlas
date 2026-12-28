"""US11320630B2/example-3: infrared lens, 4 elements, 3.355 mm, f/0.832. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10  # um
STOP = 5
EPD = 3.355 / 0.832

ROWS = [  # radius, thickness, index at the wavelength
    (11.591, 1.0, 2.585),  # 1
    (6.12, 6.57, None),
    (-12.326, 3.0, 2.585),
    (-11.5, 4.4, None),
    (INF, 1.7, None),  # 5: stop
    (9.952, 1.8, 2.585),
    (15.611, 3.89, None),
    (10.699, 1.91, 2.585),
    (38.812, 3.47, None),
    (INF, 1.0, 4.0031),  # 10
    (INF, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 4.87138e-04, -4.8e-05, 3e-06, -7.84573e-08, 0.0),
    6: (0.0, -6.1e-05, 3e-06, -1.85874e-07, 5.28598e-09, -5.15391e-11),
    9: (0.0, 4.68593e-04, -3.8e-05, 4e-06, -1.47073e-07, 2.33941e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11320630B2/example-3")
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
