"""USRE46034E/example-4: miniature camera lens, 5 elements, 3.848 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.848 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.566, 0.55, (1.5247, 56.2)),
    (-7.023, 0.15, None),
    (-3.536, 0.3, (1.6142, 26)),
    (-19.676, 0.28, None),  # 5
    (-1.837, 0.28, (1.5247, 56.2)),
    (-6.033, 0.36, None),
    (3.302, 0.85, (1.5247, 56.2)),
    (-1.614, 0.3, None),
    (-2.639, 0.33, (1.585, 29)),  # 10
    (2.922, 0.3, None),
    (INF, 0.5, (1.51633, 64.12)),
    (INF, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1514551, 2.041462e-02, -2.332746e-02, 0.0, 0.0),
    3: (0.04107515, 5.196393e-03, -3.559135e-02, 0.0, 0.0),
    5: (89.17948, -2.298304e-02, 1.782019e-02, 0.0, 0.0),
    6: (-2.682345, -1.244876e-02, -4.412886e-02, -8.375465e-03, 5.365573e-02),
    7: (-12.11874, 4.641584e-03, 1.781682e-02, 1.808663e-02, 1.095189e-02),
    8: (-19.15006, -2.420006e-02, -6.347979e-03, -8.744578e-04, 8.120666e-04),
    9: (0.0647273, 1.202224e-01, -3.910233e-02, 1.241952e-02, 4.587975e-05),
    10: (1.948054, 3.123665e-02, -3.881734e-02, 1.645138e-02, -2.866062e-03),
    11: (1.218782, -9.899569e-02, 7.341671e-03, -9.793363e-04, -3.286655e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE46034E/example-4")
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
