"""USRE47027E/example-2: miniature camera lens, 5 elements, 4.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.914, 0.8, (1.5346, 56.2)),
    (-4.55, 0.0316, None),
    (13.532, 0.341, (1.6142, 25.6)),
    (2.004, 0.487, None),  # 5
    (50.0, 0.461, (1.5346, 56.2)),
    (-15.274, 0.231, None),
    (-2.309, 0.66, (1.5346, 56.2)),
    (-1.155, 0.03, None),
    (70.0, 1.06, (1.5346, 56.2)),  # 10
    (1.531, 0.38, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.622, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.05, 2.815e-03, 1.44e-02, -3.03e-02, 0.0, 0.0, 0.0),
    3: (0.0, 4.41e-02, -7.01e-02, 3.583e-03, 0.0, 0.0, 0.0),
    4: (-41.0, -2.05e-02, 5.17e-02, -7.66e-02, 3.52e-02, 0.0, 0.0),
    5: (0.0, -9.62e-02, 1.891e-01, -1.906e-01, 1.289e-01, -3.43e-02, 0.0),
    6: (147.0, -9.32e-02, -2.63e-02, 4.7e-02, -1.86e-02, 1.19e-02, 0.0),
    7: (0.0, -7.15e-02, 1.61e-02, -3.81e-02, 1.32e-02, 5.08e-03, 0.0),
    8: (1.38, 6.86e-02, 1.84e-02, -3.5e-02, 9.312e-03, 2.952e-03, 0.0),
    9: (-2.7, -3.83e-02, 1.52e-02, 1.21e-02, -7.534e-03, 1.282e-03, 0.0),
    10: (0.0, -9.02e-02, 1.266e-02, 3.429e-03, -9.405e-04, 0.0, 0.0),
    11: (-7.2, -5.29e-02, 1.555e-02, -4.154e-03, 6.797e-04, -6.219e-05, 2.232e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE47027E/example-2")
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
