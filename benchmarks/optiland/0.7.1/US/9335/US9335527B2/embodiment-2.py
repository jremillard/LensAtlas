"""US9335527B2/embodiment-2: camera lens, 9 elements, 4.87 mm, f/3.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.87 / 3.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.47, 0.5, (1.9650826, 18.75)),  # 1: stop
    (14.4, 2.45, (1.5928244, 68.62)),
    (-81.18, 0.511, None),
    (-40.59, 0.4, (1.7853308, 41.57)),
    (5.471, 1.8236, None),  # 5
    (62.84, 0.6, (1.5312001, 56.5)),
    (8.244, 0.13, None),
    (10.656, 1.2, (2.1042006, 17)),
    (25.63, 12.404, None),
    (4.88, 1.32, (1.5891301, 61.24)),  # 10
    (-13.49, 0.1, None),
    (5.315, 1.15, (1.4969971, 81.61)),
    (10.07, 0.46, (1.7847003, 26.3)),
    (3.28, 4.686, None),
    (27.25, 1.65, (1.5312001, 56.51)),  # 15
    (-14.44, 3.46, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.364, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-4.96168, 1.49e-05, 2.48e-07, -9.48e-09, 1.07e-10),
    5: (-0.34127, 6.99e-04, 6.03e-05, 4.2e-06, -1.99e-07),
    6: (10.0, -1.23e-03, 2.27e-04, -1.23e-05, 1.28e-07),
    7: (0.144578, -2.39e-03, 1.64e-04, -1.3e-05, 2.55e-07),
    10: (-0.6742, -3.85e-04, 2.65e-06, -4.76e-06, -4.32e-07),
    11: (-0.87862, 4.33e-04, 3.2e-06, -7.13e-06, -3.05e-07),
    15: (9.960815, 1.63e-03, -1.83e-04, 9.81e-06, -2.16e-07),
    16: (-2.60425, 2.46e-03, -2.66e-04, 1.31e-05, -2.64e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335527B2/embodiment-2")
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
