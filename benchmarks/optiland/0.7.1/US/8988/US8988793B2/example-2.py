"""US8988793B2/example-2: miniature camera lens, 5 elements, 3.976 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.976 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.558, 0.6, (1.5346, 56)),  # 1: stop
    (-12.051, 0.068, None),
    (9.638, 0.32, (1.6142, 26)),
    (1.629, 0.25, None),
    (3.657, 0.597, (1.5346, 56)),  # 5
    (7.759, 0.43, None),
    (-17.253, 0.363, (1.6142, 26)),
    (-18.743, 0.123, None),
    (1.475, 0.707, (1.5346, 56)),
    (1.218, 0.235, None),  # 10
    (INF, 0.3, (1.5163, 64.12)),
    (INF, 0.689, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.436e-04, -1.697e-03, 3.632e-02, -4.223e-02, 0.0, 0.0, 0.0),
    2: (0.0, 5.202e-02, 1.418e-01, -3.879e-01, 2.062e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.663e-02, 2.84e-01, -6.571e-01, 3.96e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.159e-01, 3.142e-01, -4.591e-01, 2.641e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.049e-01, 1.795e-01, -1.117e-01, 2.213e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.107e-01, 1.462e-01, -2.267e-01, 2.435e-01, -1.238e-01, 2.546e-02, -1.262e-03),
    7: (0.0, 1.915e-01, -2.62e-01, 1.558e-01, -5.362e-02, -1.039e-02, 1.172e-02, -1.809e-03),
    8: (0.0, 6.708e-03, 3.015e-02, -4.305e-02, 1.452e-02, -3.583e-03, 1.332e-03, -2.117e-04),
    9: (-4.937, -3.147e-01, 1.677e-01, -4.332e-02, 1.805e-03, 8.019e-04, 1.304e-04, -4.485e-05),
    10: (-4.122, -1.684e-01, 8.59e-02, -3.445e-02, 9.084e-03, -1.696e-03, 2.153e-04, -1.435e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8988793B2/example-2")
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
