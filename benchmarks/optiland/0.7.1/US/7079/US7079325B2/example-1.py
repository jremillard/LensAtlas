"""US7079325B2/example-1: camera lens, 8 elements, 1 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.437, 0.237, (1.7725, 49.77)),  # 1
    (1.45, 0.522, None),
    (INF, 1.494, (1.84666, 23.82)),
    (INF, 0.368, None),
    (-2.299, 0.19, (1.7545, 51.57)),  # 5
    (2.255, 0.524, (1.83649, 41.22)),
    (-2.783, 3.183, None),
    (INF, 0.024, None),  # 8: stop
    (1.66, 0.324, (1.522, 52.2)),
    (28.521, 0.48, None),  # 10
    (11.947, 0.19, (1.84937, 35.51)),
    (1.301, 0.497, (1.48749, 70.44)),
    (-2.45, 0.639, None),
    (-1.705, 0.19, (1.84666, 23.82)),
    (-2.363, 0.024, None),  # 15
    (8.346, 0.402, (1.522, 52.2)),
    (-2.413, 1.837, None),
    (INF, 0.356, (1.5168, 64.2)),
    (INF, 0.119, None),
    (INF, 0.142, (1.5168, 64.2)),  # 20
    (INF, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.018e-01, -5.144e-02, 2.054e-02, -3.549e-03),
    2: (0.0, 1.096e-01, -1.567e-03, -2.116e-02, 3.252e-02),
    9: (0.0, -2.208e-02, 2.277e-02, -5.647e-02, -3.952e-02),
    10: (0.0, -1.588e-03, 3.355e-02, -9.916e-02, -4.677e-03),
    16: (0.0, -8.225e-03, -1.018e-03, 2.186e-03, 2.652e-02),
    17: (0.0, -2.59e-04, -5.065e-03, 7.609e-03, 2.432e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7079325B2/example-1")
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
