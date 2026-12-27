"""US7764442B2/example-1: miniature camera lens, 4 elements, 4.256 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.256 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.01, None),  # 1: stop
    (2.17, 0.748, (1.5331, 56.1)),
    (-7.337, 0.04, None),
    (7.055, 0.369, (1.6142, 25.4)),
    (2.008, 0.958, None),  # 5
    (-4.212, 0.689, (1.5331, 56.1)),
    (-1.025, 0.044, None),
    (2.427, 0.43, (1.5331, 56.1)),
    (0.859, 0.6, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.984923, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.7666, -2.83e-03, -8.262e-03, 1.206e-02, -2.814e-02, 0.0),
    3: (38.28, -7.022e-03, -1.661e-02, 2.209e-02, -1.118e-03, 0.0),
    4: (7.428, -5.36e-02, -1.603e-02, 5.71e-02, -1.194e-02, 0.0),
    5: (1.231, -5.678e-02, -2.117e-02, 3.793e-02, -1.508e-02, 0.0),
    6: (4.156, 6.791e-02, -4.237e-02, 2.236e-02, -6.058e-03, 8.176e-04),
    7: (-5.04, -3.991e-02, 1.997e-02, -7.585e-03, 4.472e-03, -7.566e-04),
    8: (-7.552, -7.152e-02, 1.502e-02, -3.278e-04, -1.776e-04, 7.209e-06),
    9: (-4.901, -5.123e-02, 1.238e-02, -2.467e-03, 2.956e-04, -1.799e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7764442B2/example-1")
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
