"""US11092776B2/example-2: miniature camera lens, 5 elements, 0.87 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 0.87 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (14.0329, 1.0, (1.743, 49.22)),
    (3.4793, 2.146, None),
    (18.1956, 0.8037, (1.544, 55.86)),
    (1.8, 1.4041, None),  # 5
    (-9.149, 0.9987, (1.661, 20.37)),
    (-3.37, 1.3063, None),
    (INF, 0.8339, None),  # 8: stop
    (3.0577, 1.4887, (1.697, 55.46)),
    (-0.9678, 0.05, None),  # 10
    (-0.7909, 0.4, (1.661, 20.37)),
    (-1.7736, 0.3491, None),
    (INF, 0.61, (1.517, 64.17)),
    (INF, 1.268, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.794071e-02, -1.239915e-02, 1.121893e-03, -3.727015e-05, 0.0),
    5: (-6.400111, 1.936259e-01, -5.540075e-02, 4.173892e-03, 0.0, 0.0),
    6: (0.0, 2.651053e-02, -1.975522e-04, -6.71517e-04, 0.0, 0.0),
    7: (0.0, 3.293261e-02, -7.244497e-03, 1.389994e-03, 0.0, 0.0),
    9: (0.0, 5.650915e-03, -3.347736e-02, 1.671009e-02, -8.54331e-03, 0.0),
    10: (-0.7616447, 1.282899e-01, 4.6675e-04, -1.137488e-02, 3.729226e-03, -4.077999e-04),
    11: (-0.9426743, 2.620588e-01, -7.448148e-02, 2.384125e-02, -4.13521e-03, 0.0),
    12: (0.0, 1.657169e-01, -4.543016e-02, 3.37563e-02, -1.219801e-02, 1.537473e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092776B2/example-2")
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
