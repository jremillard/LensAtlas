"""US9389395B2/example-4: miniature camera lens, 4 elements, 2.68 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.68 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.856, 0.702, (1.5438, 55.57)),
    (-2.564, 0.016, None),
    (5.695, 0.19, (1.6349, 23.97)),
    (1.557, 0.473, None),  # 5
    (-2.612, 0.684, (1.5348, 55.66)),
    (-0.644, 0.043, None),
    (2.082, 0.353, (1.5348, 55.66)),
    (0.543, 0.33, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.652, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, 0.0, -3.38e-02, -1.207e-01, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 4.799e-01, -5.332e-01, -8.536e-03, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 8.347e-01, -5.726e-01, 2.112e-02, 0.0, 0.0, 0.0),
    5: (-1.0, 0.0, 2.76e-01, 2.162e-02, -1.253e-01, 0.0, 0.0, 0.0),
    6: (-1.0, 0.0, -3.012e-01, 3.276e-01, -1.236e-01, 0.0, 0.0, 0.0),
    7: (-5.308, 0.0, 2.02e-01, -3.056e-01, 3.281e-01, -1.092e-01, 0.0, 0.0),
    8: (-1.0, 0.0, 4.931e-02, 2.808e-02, 6.462e-03, -1.768e-02, 6.816e-03, -8.452e-04),
    9: (-5.558, 0.0, 4.998e-02, -9.423e-03, -2.415e-03, 1.933e-03, -4.712e-04, 4.178e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389395B2/example-4")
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
