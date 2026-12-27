"""US8411374B2/example-8: miniature camera lens, 5 elements, 4.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.37, None),  # 1: stop
    (1.852, 0.72, (1.53463, 56.22)),
    (-6.069, 0.05, None),
    (5.442, 0.33, (1.61417, 25.64)),
    (1.496, 0.56, None),  # 5
    (9.7, 0.49, (1.53463, 56.22)),
    (-6.901, 0.24, None),
    (-1.544, 0.56, (1.53463, 56.22)),
    (-0.91, 0.19, None),
    (10.666, 0.44, (1.53463, 56.22)),  # 10
    (1.253, 0.5, None),
    (INF, 0.65, (1.51633, 64.14)),
    (INF, 0.62, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.676, 1.61049e-02, 2.26171e-03, 5.41444e-03, 0.0, 0.0),
    3: (-185.53, 1.15829e-02, 3.11626e-02, -2.18882e-02, 0.0, 0.0),
    4: (-31.283, -3.28836e-02, 7.18491e-02, -5.98942e-02, 5.19789e-03, 0.0),
    5: (-0.716, -1.41727e-01, 1.76225e-01, -1.18361e-01, 3.12245e-02, 0.0),
    6: (-88.287, -4.64226e-02, -2.55239e-02, 1.32528e-02, 2.60246e-03, 0.0),
    7: (-0.369, -9.20295e-02, 5.56217e-02, -4.51346e-02, 1.82754e-02, 0.0),
    8: (-0.092, 1.22811e-02, 1.08701e-01, -4.29172e-02, 1.3603e-02, -1.99685e-03),
    9: (-2.616, -2.02901e-02, -3.83308e-03, 2.42e-02, -4.01659e-03, -5.3441e-04),
    10: (0.0, -8.54285e-02, -7.10526e-03, 3.52045e-03, 1.31509e-03, -2.84334e-04),
    11: (-8.928, -7.72434e-02, 1.61168e-02, -3.79642e-03, 6.16874e-04, -5.37424e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8411374B2/example-8")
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
