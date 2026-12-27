"""US7567392B2/embodiment-3: miniature camera lens, 3 elements, 5.21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 5.21 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.945, 1.21, (1.583, 59.5)),  # 1
    (5.123, 0.36, None),
    (INF, 0.78, None),  # 3: stop
    (-1.273, 0.75, (1.821, 24.1)),
    (-1.68, 0.1, None),  # 5
    (4.297, 1.5, (1.53, 55.8)),
    (5.493, 1.19, None),
    (INF, 0.3, (1.562, 64.2)),
    (INF, 0.37, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.7232, 1.319e-02, 3.715e-04, 1.628e-03, -3.596e-04, 0.0, 0.0, 0.0, 0.0),
    2: (14.9398, -1.597e-02, -1.253e-02, 7.217e-03, -6.081e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.6711, -3.318e-02, -5.75e-02, 8.944e-02, -2.374e-01, 2.766e-01, -1.448e-01, -1.414e-03, 1.555e-05),
    5: (0.1089, -2.577e-02, 3.76e-02, -1.535e-02, 5.219e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-62.7112, -1.118e-02, 4.69e-03, -5.659e-04, 2.66e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-29.9153, -1.745e-02, 4.289e-04, 7.831e-05, 5.032e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7567392B2/embodiment-3")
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
