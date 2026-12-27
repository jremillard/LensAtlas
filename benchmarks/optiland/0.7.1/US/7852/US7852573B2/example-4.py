"""US7852573B2/example-4: miniature camera lens, 2 elements, 1.339 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.339 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (0.723, 0.28, (1.509, 56.2)),
    (1.303, 0.168, None),
    (1.119, 0.468, (1.509, 56.2)),
    (-20.0, 0.1, None),  # 5
    (INF, 0.3, (1.562, 64.17)),
    (INF, 0.486096, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.388, -2.128e-01, -3.206e+01, 4.118e+02, -7.724e+02, 0.0),
    3: (-50.89, -1.266e+00, 1.424e+01, -3.766e+02, 1.954e+03, 0.0),
    4: (-37.36, -1.053e+00, 1.175e+00, -3.507e+01, -9.363e+01, -2.921e+03),
    5: (0.0, 1.107e-01, -1.21e+00, 3.455e-01, -4.553e+00, 1.581e+00),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7852573B2/example-4")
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
