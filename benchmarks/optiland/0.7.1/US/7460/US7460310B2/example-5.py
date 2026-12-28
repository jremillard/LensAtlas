"""US7460310B2/example-5: camera lens, 7 elements, 7.31 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.31 / 2.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.895, 1.55, (1.883, 40.8)),  # 1
    (6.349, 1.9, None),
    (10.176, 2.0, (1.84666, 23.9)),
    (22.461, 18.36, None),
    (INF, -0.5, None),  # 5: stop
    (5.18, 2.45, (1.8061, 40.9)),
    (-56.885, 0.18, None),
    (-44.837, 0.6, (1.72825, 28.5)),
    (4.208, 0.89, None),
    (11.309, 0.55, (1.90136, 31.6)),  # 10
    (7.419, 1.6, (1.63854, 55.4)),
    (-22.348, 7.13, None),
    (22.105, 1.75, (1.48749, 70.2)),
    (300.0, 3.59, None),
    (INF, 1.0, (1.51633, 64.1)),  # 15
    (INF, 0.46877, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.03494, 2.12749e-04, 2.87627e-06, -5.79135e-08, 7.53642e-10),
    6: (-0.360747, -2.17817e-05, 1.52245e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7460310B2/example-5")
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
