"""US9661199B2/table-3: miniature camera lens, 3 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.41, 0.607, (1.63, 23)),  # 1
    (2.32, 0.259, None),
    (INF, 0.188, None),  # 3: stop
    (-12.05, 0.32, (1.63, 23)),
    (3.2, 0.051, None),  # 5
    (5.79, 0.709, (1.8, 45.5)),
    (-2.55, 4.116, None),
    (INF, 0.1, (1.52, 64.2)),
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.969, 3.12e-03, -3.25e-03, -2.62e-04, -5.79e-04),
    2: (-0.622, 6.7e-03, -4.25e-03, 3.92e-04, -2.38e-03),
    4: (-0.983, -1.04e-01, 4.31e-02, -2.04e-02, 2.74e-03),
    5: (0.32, -9.63e-02, 3.48e-02, -1.68e-02, 5.42e-03),
    6: (-0.879, -7.94e-03, -1.4e-02, 4.82e-03, 1.96e-04),
    7: (1.0, 3.24e-03, 1.17e-03, 4.02e-04, -6.42e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9661199B2/table-3")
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
