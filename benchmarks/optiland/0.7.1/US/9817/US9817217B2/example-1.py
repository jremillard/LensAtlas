"""US9817217B2/example-1: camera lens, 5 elements, 5.53 mm, f/1.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.53 / 1.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.0, 0.8, (1.51633, 64.14)),  # 1
    (4.826, 1.02, None),
    (7.234, 1.51, (1.92286, 18.9)),
    (30.0, 0.97, None),
    (INF, 0.93, None),  # 5: stop
    (-5.21, 1.8, (1.84666, 23.78)),
    (7.902, 2.58, (1.717, 47.93)),
    (-6.369, 0.15, None),
    (7.776, 2.67, (1.61881, 63.85)),
    (-12.064, 1.0, None),  # 10
    (INF, 0.3, (1.54437, 70.71)),
    (INF, 6.35, None),
    (INF, 0.4, (1.5068, 46.07)),
    (INF, 1.003022, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.10208, -5.16075e-04, -1.69452e-06, 3.12012e-08, -1.87456e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9817217B2/example-1")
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
