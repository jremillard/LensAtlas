"""US7460310B2/example-3: camera lens, 7 elements, 7.93 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.93 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.006, 1.55, (1.84862, 40)),  # 1
    (6.174, 1.88, None),
    (10.342, 2.05, (1.84666, 23.9)),
    (28.454, 17.66, None),
    (INF, -0.8, None),  # 5: stop
    (5.425, 2.55, (1.80447, 40.9)),
    (INF, 0.65, (1.72825, 28.5)),
    (4.382, 0.79, None),
    (11.874, 0.6, (1.76182, 26.5)),
    (7.859, 1.6, (1.62299, 58.2)),  # 10
    (-29.448, 6.91, None),
    (17.062, 1.8, (1.48749, 70.2)),
    (1266.784, 5.2, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 0.49705, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.32833, 8.15957e-07, -1.39267e-07, 5.8511e-09, -3.87833e-11, 0.0),
    2: (-1.04126, 2.25136e-04, 8.82013e-07, 2.07016e-09, 1.65137e-10, 0.0),
    6: (-0.164642, -1.31383e-04, -1.40227e-06, -1.30353e-07, -1.63698e-09, 7.71946e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7460310B2/example-3")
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
