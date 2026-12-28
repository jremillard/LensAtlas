"""US11391925B2/table-5: wide-angle lens, 6 elements, 0.9 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.9 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.319, 1.0, (1.804, 46.5)),  # 1
    (3.105, 1.543, None),
    (4.378, 0.484, (1.536, 56)),
    (0.872, 1.651, None),
    (3.171, 1.301, (1.64, 23.5)),  # 5
    (-41.0, 0.358, None),
    (INF, 0.09, None),  # 7: stop
    (26.147, 1.278, (1.804, 39.6)),
    (-2.96, 0.181, None),
    (3.357, 0.364, (1.64, 23.5)),  # 10
    (0.678, 0.0, None),
    (0.678, 2.757, (1.536, 56)),
    (-2.164, 0.11, None),
    (INF, 0.33, (1.517, 64.2)),
    (INF, 0.364, None),  # 15
    (INF, 0.44, (1.517, 64.2)),
    (INF, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-10.7, 8.85e-03, -5.05e-03, 1.28e-03, -1.6e-04, 9.84e-06, -2.69e-07),
    4: (-0.896, 2.26e-02, 2.51e-02, -1.1e-02, 3.66e-03, 4.51e-04, 1.29e-03),
    5: (-4.39, 3.78e-02, 4.87e-03, 1.92e-03, 4.79e-04, -6.8e-04, 5.21e-04),
    6: (0.0, 3.55e-02, 2.06e-02, -5.22e-02, 1.54e-01, -2.24e-01, 1.26e-01),
    10: (0.043, -3.4e-02, 9.06e-03, 1.52e-03, 3.43e-03, -1.16e-03, -4.71e-03),
    11: (-1.25, 2.5e-02, 5.51e-02, -5.04e-05, 2.86e-03, 2.04e-04, -5.22e-03),
    12: (-1.25, 2.5e-02, 5.51e-02, -5.04e-05, 2.86e-03, 2.04e-04, -5.22e-03),
    13: (-6.38, 1.75e-03, 1.13e-03, -2.17e-03, 3.7e-04, -3.77e-06, -3.92e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11391925B2/table-5")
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
