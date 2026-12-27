"""US10976522B2/table-21: camera lens, 6 elements, 11 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 11 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.829, 7.732, (1.55332, 71.7)),  # 1
    (6.183, 1.325, None),
    (64.504, 2.223, (1.82115, 24.1)),
    (14.108, 5.307, None),
    (INF, 0.18, None),  # 5: stop
    (5.843, 1.326, (1.55332, 71.7)),
    (30.876, 0.1, None),
    (12.836, 1.6, (1.55032, 75.5)),
    (-13.093, 0.7, (1.92119, 24)),
    (30.572, 0.1, None),  # 10
    (6.037, 3.012, (1.55332, 71.7)),
    (-6.765, 2.055, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.0, -6.73968e-07, 2.28553e-06, -1.18627e-06, 5.1962e-08, -9.79625e-10, 7.92505e-12, -1.38974e-14, -8.49025e-17),
    2: (-1.0, 1.88495e-03, -3.12348e-04, 1.27492e-05, 1.38634e-06, -1.1541e-07, 2.30718e-09, 0.0, 0.0),
    3: (-1.0, 8.18262e-03, -1.01357e-03, 7.75466e-05, -3.11619e-06, 4.97278e-08, 0.0, 0.0, 0.0),
    4: (-1.0, 1.014e-02, -2.0325e-03, 1.96738e-04, -9.93824e-06, 2.04916e-07, 0.0, 0.0, 0.0),
    6: (0.0, -3.07212e-03, 8.04937e-03, -1.20644e-02, 8.50351e-03, -2.42048e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.65885e-03, -3.49008e-04, 1.1675e-03, -5.18442e-04, 4.86992e-05, 0.0, 0.0, 0.0),
    11: (0.0, -1.74966e-03, -1.58221e-04, 1.00942e-04, -8.96702e-06, 2.37046e-07, 0.0, 0.0, 0.0),
    12: (0.0, -2.10257e-02, 5.31297e-03, -8.43334e-04, 7.78481e-05, -2.74338e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-21")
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
