"""US7505214B2/example-2: camera lens, 12 elements, 7.05 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 7.05 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.313, 1.4, (1.84666, 23.9)),  # 1
    (21.579, 1.2, (1.69591, 17.7)),
    (26.702, 5.4, (1.48749, 70.2)),
    (-145.649, 0.2, None),
    (22.431, 3.9, (1.603112, 60.6)),  # 5
    (142.419, 0.79, None),
    (67.799, 0.8, (1.882997, 40.8)),
    (7.461, 3.04, None),
    (-18.478, 0.65, (1.48749, 70.2)),
    (23.37, 0.8, None),  # 10
    (15.221, 1.5, (1.92286, 18.9)),
    (43.076, 22.1, None),
    (11.065, 3.0, (1.6935, 53.2)),
    (258.471, 1.46, None),
    (INF, 2.4, None),  # 15: stop
    (28.629, 0.65, (1.84666, 23.9)),
    (9.217, 0.49, None),
    (19.22, 2.1, (1.583126, 59.4)),
    (-107.249, 5.96, None),
    (15.414, 2.8, (1.834807, 42.7)),  # 20
    (-15.151, 0.6, (1.84666, 23.9)),
    (-1548.56, 6.0, None),
    (INF, 1.1, (1.5, 60)),
    (INF, 0.8, (1.55, 70)),
    (INF, 0.73, None),  # 25
    (INF, 0.56, (1.5, 60)),
    (INF, 2.870639, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.563151, -1.42807e-05, -8.61976e-08, -9.72875e-10),
    18: (4.82109, -9.90828e-05, 1.01528e-07, -3.9891e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7505214B2/example-2")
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
