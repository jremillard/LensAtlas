"""US8842378B2/example-4: miniature camera lens, 4 elements, 4.654 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.654 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.695, 0.6338, (1.5247, 56.2)),
    (-3.839, 0.08, None),
    (-2.363, 0.3089, (1.585, 29)),
    (-106.518, 1.0497, None),  # 5
    (-1.593, 0.6699, (1.585, 29)),
    (-1.892, 0.05, None),
    (1.358, 0.5015, (1.5247, 56.2)),
    (1.161, 0.7, None),
    (INF, 0.3, (1.51633, 64.12)),  # 10
    (INF, 0.9961, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.4198477, 1.181523e-03, -6.495178e-02, 1.363026e-01, -1.374222e-01, 0.0, 0.0, 0.0),
    3: (-12.97813, -4.268352e-02, -4.601343e-02, 7.908415e-02, -9.983359e-02, 0.0, 0.0, 0.0),
    6: (-4.565055, -1.221993e-01, 1.937259e-02, -9.214001e-02, -1.103217e-01, 4.127733e-02, 9.204231e-02, -8.70976e-02),
    7: (-0.01343932, 7.209626e-03, 2.324196e-02, -2.653377e-02, 2.9676e-03, 1.794455e-03, -1.748302e-04, 1.351646e-04),
    8: (-1.949071, -1.509605e-01, 3.938322e-02, -3.884382e-04, -1.294363e-03, -5.706405e-05, 2.970576e-05, -2.176238e-07),
    9: (-2.201525, -1.448507e-01, 3.944284e-02, -3.444687e-03, -5.280442e-04, 4.557904e-05, 1.223691e-05, -1.966983e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8842378B2/example-4")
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
