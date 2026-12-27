"""US7764442B2/example-3: miniature camera lens, 4 elements, 4.63 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.63 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (2.169, 0.737, (1.5331, 56.1)),
    (-7.337, 0.041, None),
    (7.316, 0.384, (1.6142, 25.4)),
    (1.98, 0.98, None),  # 5
    (-3.964, 0.835, (1.5331, 56.1)),
    (-1.025, 0.029, None),
    (2.449, 0.419, (1.5331, 56.1)),
    (0.858, 0.6, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 1.203804, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.7557, -2.474e-03, -6.411e-03, 1.314e-02, -3.03e-02, 0.0),
    3: (38.28, -7.022e-03, -1.661e-02, 2.209e-02, -1.118e-03, 0.0),
    4: (10.14, -5.175e-02, -1.9e-02, 5.677e-02, -8.378e-03, 0.0),
    5: (1.247, -5.616e-02, -2.088e-02, 3.803e-02, -1.403e-02, 0.0),
    6: (3.946, 6.754e-02, -4.164e-02, 2.262e-02, -5.939e-03, 8.916e-04),
    7: (-5.558, -4.046e-02, 1.964e-02, -7.657e-03, 4.446e-03, -7.675e-04),
    8: (-6.386, -7.121e-02, 1.502e-02, -3.203e-04, -1.73e-04, 8.969e-06),
    9: (-5.172, -5.222e-02, 1.251e-02, -2.441e-03, 2.988e-04, -1.77e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7764442B2/example-3")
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
