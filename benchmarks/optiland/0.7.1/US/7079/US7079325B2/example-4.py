"""US7079325B2/example-4: camera lens, 8 elements, 1 mm, f/3.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 3.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.916, 0.066, (1.84666, 23.82)),  # 1
    (INF, 0.0, None),
    (INF, 1.531, (1.84666, 23.82)),
    (INF, 0.306, None),
    (-2.041, 0.163, (1.50371, 68.17)),  # 5
    (5.39, 0.061, None),
    (4.239, 0.545, (1.84666, 23.82)),
    (-5.046, 2.9, None),
    (INF, 0.79, None),  # 9: stop
    (1.271, 0.668, (1.61648, 57.91)),  # 10
    (-3.813, 0.143, (1.84875, 31.94)),
    (6.235, 0.253, None),
    (2.775, 0.323, (1.80178, 24.7)),
    (1.132, 0.02, None),
    (0.864, 0.255, (1.522, 52.2)),  # 15
    (1.896, 0.139, None),
    (2.494, 0.239, (1.48749, 70.44)),
    (-14.942, 1.189, None),
    (INF, 0.297, (1.5168, 64.2)),
    (INF, 0.097, None),  # 20
    (INF, 0.116, (1.5168, 64.2)),
    (INF, 0.102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.426e-01, -4.604e-02, 1.691e-02, -1.35e-03, 0.0),
    5: (0.0, -6.456e-01, 1.058e+00, -1.061e+00, 2.821e-01, 0.0),
    6: (0.0, -4.417e-01, 1.085e+00, -1.249e+00, 5.565e-01, 0.0),
    15: (0.0, -3.747e-02, -5.156e-01, 1.247e+00, -4.456e+00, -9.748e-01),
    16: (0.0, 3.08e-01, -6.655e-01, 4.476e+00, -1.63e+01, 1.438e+01),
    17: (0.0, -1.16e-02, 1.484e-01, -5.328e-01, 8.979e-01, -5.624e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7079325B2/example-4")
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
