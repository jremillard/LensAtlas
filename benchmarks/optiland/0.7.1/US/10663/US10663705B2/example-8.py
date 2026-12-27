"""US10663705B2/example-8: camera lens, 13 elements, 11.95 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 11.95 / 1.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.0, 1.5, (1.48749, 70.23)),  # 1
    (20.352, 4.18, None),
    (22.897, 1.5, (1.497, 81.61)),
    (13.436, 4.0, None),
    (26.35, 5.03, (1.85478, 24.8)),  # 5
    (76.295, 1.2, (1.437, 95)),
    (17.0, 15.18, None),
    (-15.995, 3.0, (1.48749, 70.23)),
    (-14.283, 1.2, (1.64475, 33.54)),
    (85.276, 3.27, (1.84666, 23.88)),  # 10
    (-213.311, 1.1, None),
    (INF, 1.5, None),  # 12: stop
    (45.405, 5.56, (1.7432, 49.34)),
    (-25.578, 0.2, None),
    (50.511, 7.22, (1.437, 95)),  # 15
    (-23.847, 0.86, None),
    (-135.825, 1.2, (1.85478, 24.8)),
    (29.364, 4.72, None),
    (36.457, 5.5, (1.79952, 42.22)),
    (-77.603, 2.64, None),  # 20
    (58.885, 1.69, (1.91082, 35.25)),
    (27.913, 4.71, None),
    (38.651, 5.51, (1.7432, 49.34)),
    (-76.495, 10.67, None),
    (INF, 4.0, (1.51633, 64.1)),  # 25
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.67381e-06, -1.52838e-08, 0.0),
    4: (-1.73, 4.50965e-05, -9.37725e-08, 0.0),
    13: (0.0, -1.81144e-05, 5.36818e-08, 0.0),
    14: (0.0, 2.39398e-05, 1.85863e-08, 2.49805e-10),
    23: (0.0, 1.79461e-05, 2.84439e-08, -2.73318e-11),
    24: (0.0, 3.73837e-05, 2.54385e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-8")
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
