"""US8467137B2/example-6: miniature camera lens, 5 elements, 3.735 mm, f/2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.735 / 2.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.695, 0.619, (1.535, 56.2)),
    (-5.187, 0.025, None),
    (28.084, 0.29, (1.614, 25.6)),
    (2.032, 0.37, None),  # 5
    (7.899, 0.489, (1.535, 56.2)),
    (7.618, 0.332, None),
    (-7.236, 0.613, (1.535, 56.2)),
    (-0.902, 0.183, None),
    (-6.707, 0.486, (1.535, 56.2)),  # 10
    (1.058, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.536, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.543, 2.455e-02, 1.481e-02, -6.848e-02, 0.0, 0.0, 0.0),
    3: (0.0, 1.026e-01, -3.046e-01, 1.204e-01, 0.0, 0.0, 0.0),
    4: (0.0, 3.524e-02, -9.636e-02, -1.443e-01, 1.924e-01, 0.0, 0.0),
    5: (-0.5102, -7.046e-02, 2.384e-01, -3.299e-01, 2.48e-01, -6.192e-02, 0.0),
    6: (-34.98, -1.198e-01, -5.589e-03, 1.233e-01, -9.417e-02, 2.174e-02, 0.0),
    7: (0.0, -8.138e-02, -1.02e-01, 1.061e-01, -5.521e-02, 9.084e-03, 0.0),
    8: (0.0, 4.2e-02, -6.957e-02, -7.079e-02, 7.988e-02, -2.896e-02, 0.0),
    9: (-4.184, -1.332e-01, 1.594e-01, -1.711e-01, 8.845e-02, -1.52e-02, 0.0),
    10: (0.0, -1.55e-01, 5.556e-02, -5.441e-03, 0.0, 0.0, 0.0),
    11: (-8.078, -1.204e-01, 6.156e-02, -2.281e-02, 4.969e-03, -5.872e-04, 2.829e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8467137B2/example-6")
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
