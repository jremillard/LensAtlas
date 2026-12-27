"""US7764442B2/example-2: miniature camera lens, 4 elements, 4.112 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.112 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (1.981, 0.693, (1.5331, 56.1)),
    (-7.337, 0.035, None),
    (9.16, 0.295, (1.6142, 25.4)),
    (2.146, 1.002, None),  # 5
    (-4.566, 0.724, (1.5331, 56.1)),
    (-1.093, 0.045, None),
    (2.583, 0.471, (1.5331, 56.1)),
    (0.89, 0.6, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.795086, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.5678, -1.066e-03, -1.993e-02, 1.232e-02, -9.613e-03, 0.0),
    3: (38.28, -7.022e-03, -1.661e-02, 2.209e-02, -1.118e-03, 0.0),
    4: (14.24, -5.208e-02, -1.465e-04, 7.146e-02, -3.689e-02, 0.0),
    5: (1.474, -5.223e-02, -2.714e-03, 4.349e-02, -2.494e-02, 0.0),
    6: (4.25, 6.035e-02, -4.287e-02, 2.293e-02, -5.782e-03, 8.216e-04),
    7: (-5.335, -2.916e-02, 1.959e-02, -7.748e-03, 4.514e-03, -6.96e-04),
    8: (-7.513, -6.796e-02, 1.552e-02, -2.881e-04, -1.777e-04, 4.634e-06),
    9: (-4.727, -5.05e-02, 1.312e-02, -2.441e-03, 2.923e-04, -1.856e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7764442B2/example-2")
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
