"""US8508865B2/table-5: miniature camera lens, 4 elements, 3.548 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.548 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.622, 0.657, (1.544, 56.1)),
    (-5.899, 0.06, None),
    (42.323, 0.33, (1.64, 23.4)),
    (2.351, 0.75, None),  # 5
    (-2.312, 0.605, (1.544, 56.1)),
    (-0.847, 0.099, None),
    (3.569, 0.406, (1.544, 56.1)),
    (0.858, 0.5, None),
    (INF, 0.3, (1.517, 64.17)),  # 10
    (INF, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8613, 2.8158e-03, -4.3287e-04, -3.2208e-02, -1.3428e-02, 0.0),
    3: (-204.23, -5.1127e-02, -1.1561e-01, 1.9288e-01, -7.1225e-02, 0.0),
    4: (0.0, 8.2588e-02, -3.1616e-01, 5.0718e-01, -1.7875e-01, 0.0),
    5: (4.5761, 2.6619e-02, -1.3618e-01, 1.6316e-01, -4.2345e-02, 0.0),
    6: (-1.0772, 2.315e-02, -1.2204e-01, 1.1094e-01, -7.5557e-02, 2.5327e-02),
    7: (-3.9563, -1.2785e-01, 3.0552e-02, -4.5331e-03, 1.9723e-02, -4.9585e-03),
    8: (0.55583, -2.0862e-01, 6.7544e-02, 5.9718e-03, -8.0847e-03, 1.2461e-03),
    9: (-6.1695, -1.2704e-01, 5.1197e-02, -1.6854e-02, 3.4207e-03, -3.4154e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508865B2/table-5")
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
