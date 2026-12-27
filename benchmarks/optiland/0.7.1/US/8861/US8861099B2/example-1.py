"""US8861099B2/example-1: miniature camera lens, 6 elements, 3.66 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.664, 0.49, (1.5346, 56.2)),  # 1: stop
    (55.973, 0.01, None),
    (2.584, 0.256, (1.6355, 23.9)),
    (1.736, 0.357, None),
    (-6.143, 0.557, (1.5438, 55.8)),  # 5
    (-3.031, 0.31, None),
    (-3.571, 0.603, (1.5438, 55.8)),
    (-1.087, 0.048, None),
    (-2.172, 0.297, (1.6355, 23.9)),
    (-4.137, 0.051, None),  # 10
    (5.706, 0.483, (1.5346, 56.2)),
    (1.014, 0.4, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3931, 2.248e-02, 2.869e-03, 2.071e-03, -7.364e-03),
    2: (0.0, -1.757e-02, 5.509e-02, -2.15e-02, -5.117e-02),
    3: (-7.847, -5.725e-02, 1.1e-01, -3.55e-02, -6.239e-02),
    4: (1.488, -1.248e-01, 4.036e-02, 4.55e-02, -5.377e-02),
    5: (0.0, -5.07e-02, -2.739e-02, 1.624e-02, 9.241e-02),
    6: (0.9587, -3.945e-02, 2.979e-02, -5.416e-02, 5.463e-02),
    7: (1.318, -1.363e-02, 4.633e-03, -4.068e-04, -1.838e-03),
    8: (-1.174, 1.264e-01, -9.436e-02, 4.639e-02, -8.842e-03),
    9: (0.4381, -4.305e-02, 1.826e-02, -7.458e-04, -1.245e-03),
    10: (-2.53, -2.632e-03, -1.464e-03, -1.408e-04, 2.518e-04),
    11: (-449.0, -4.139e-02, 6.768e-03, 2.909e-04, -7.624e-05),
    12: (-6.909, -4.366e-02, 7.908e-03, -1.354e-03, 7.761e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8861099B2/example-1")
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
