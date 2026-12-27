"""US9001439B2/example-6: wide-angle lens, 4 elements, 3.29 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.29 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-248.85, 0.893, (1.544, 55.5)),  # 1
    (122.072, 1.5, None),
    (-23.343, 1.0, (1.636, 23.9)),
    (-7.926, 0.097, None),
    (-149.695, 1.0, (1.636, 23.9)),  # 5
    (-7.011, 0.2, None),
    (INF, 0.8, None),  # 7: stop
    (8.308, 0.998, (1.619, 63.9)),
    (-4.392, 2.445, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -2.576e-04, 1.094e-05, -6.006e-08, -8.51e-10, 0.0),
    2: (0.0, 1.196e-02, -3.436e-04, 1.043e-05, 4.409e-05, 6.831e-10),
    3: (0.0, 1.068e-03, -8.122e-04, 0.0, 0.0, 0.0),
    4: (0.0, 9.022e-03, 9.202e-03, 0.0, 0.0, 0.0),
    5: (0.0, 2.915e-02, 1.31e-02, 0.0, 0.0, 0.0),
    6: (-42.26, -1.975e-03, 1.276e-02, 0.0, 0.0, 0.0),
    8: (0.0, -1.941e-02, 3.219e-03, 0.0, 0.0, 0.0),
    9: (0.0, -3.233e-02, 2.626e-03, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001439B2/example-6")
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
