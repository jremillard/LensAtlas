"""US7460310B2/example-1: camera lens, 7 elements, 7.93 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.93 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.423, 1.55, (1.883, 40.8)),  # 1
    (6.314, 1.85, None),
    (10.326, 2.0, (1.84666, 23.9)),
    (28.197, 17.54, None),
    (INF, -0.5, None),  # 5: stop
    (5.33, 2.5, (1.80447, 40.9)),
    (222.954, 0.6, (1.72825, 28.5)),
    (4.325, 0.85, None),
    (12.141, 0.55, (1.76182, 26.5)),
    (7.382, 1.85, (1.63854, 55.4)),  # 10
    (-30.79, 7.04, None),
    (18.849, 1.75, (1.48749, 70.2)),
    (-144.718, 5.25, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 0.494894, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-16.303, 1.86896e-06, -2.36716e-07, 1.22911e-08, -9.31092e-11),
    2: (-1.0487, 2.13256e-04, 3.10874e-07, 1.71783e-08, 3.75653e-10),
    6: (-0.292226, -2.16462e-05, 1.48039e-07, 2.80255e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7460310B2/example-1")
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
