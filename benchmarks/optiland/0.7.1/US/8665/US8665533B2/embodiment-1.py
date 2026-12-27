"""US8665533B2/embodiment-1: camera lens, 5 elements, 6.5 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.5 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (92.437, 0.5, (1.517, 52.1)),  # 1
    (4.789, 1.088, None),
    (5.743, 1.426, (1.821, 24.1)),
    (7.271, 10.541, None),
    (INF, 0.0, None),  # 5: stop
    (3.898, 1.396, (1.768, 49.2)),
    (-18.813, 0.11, None),
    (8.631, 0.762, (1.821, 24.1)),
    (2.83, 4.664, None),
    (200.0, 1.408, (1.883, 40.8)),  # 10
    (-14.939, 2.985, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.690644, -2.061899e-05, -6.329558e-06, -1.533885e-06, 7.263593e-08),
    4: (-9.233583, 2.151908e-03, -1.988188e-04, 7.151402e-06, -1.177426e-07),
    6: (-1.040585, 8.50799e-04, -1.052304e-06, -1.893851e-05, 0.0),
    8: (0.711831, -3.961101e-03, 5.045714e-04, 0.0, 0.0),
    9: (-1.0, 1.642222e-03, 1.147907e-03, -4.533634e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8665533B2/embodiment-1")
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
