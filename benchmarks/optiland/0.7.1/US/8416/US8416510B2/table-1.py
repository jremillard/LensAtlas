"""US8416510B2/table-1: wide-angle lens, 5 elements, 1.851 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 1.851 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.406, 0.6, (1.835, 43)),  # 1
    (2.35, 2.3, None),
    (-9.641, 3.5, (1.56116, 56)),
    (-3.702, 0.2, None),
    (INF, 0.3, None),  # 5: stop
    (4.218, 1.0, (1.53116, 56)),
    (-9.297, 0.1, None),
    (8.785, 1.8, (1.618, 63.4)),
    (-1.809, 0.6, (1.84666, 23.8)),
    (-7.761, 0.7, None),  # 10
    (INF, 0.7, (1.51633, 64.1)),
    (INF, 1.3775, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -1.573655e-02, -7.165392e-04),
    4: (-6.959594, -1.041797e-02, 1.084409e-03),
    6: (0.0, 1.572407e-02, -1.053072e-03),
    7: (-18.50646, 5.272065e-03, 1.655956e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8416510B2/table-1")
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
