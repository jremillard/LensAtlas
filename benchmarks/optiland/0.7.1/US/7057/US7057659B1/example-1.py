"""US7057659B1/example-1: camera lens, 5 elements, 5.56 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.56 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.002, 2.42, (1.84666, 23.78)),  # 1: stop
    (56.971, 0.25, None),
    (8.44, 0.87, (1.48749, 70.21)),
    (2.551, 2.43, None),
    (INF, 1.0, None),  # 5
    (INF, 1.2, None),
    (-8.754, 0.8, (1.84666, 23.78)),
    (10.5, 3.77, (1.72916, 54.68)),
    (-5.469, 0.15, None),
    (10.25, 3.33, (1.56384, 60.67)),  # 10
    (-12.678, 2.0, None),
    (INF, 1.91, (1.51633, 64.14)),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 1.87, None),
    (INF, 0.75, (1.48749, 70.23)),  # 15
    (INF, 1.4633, None),
]

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -3.6137e-04, 6.0453e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7057659B1/example-1")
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
