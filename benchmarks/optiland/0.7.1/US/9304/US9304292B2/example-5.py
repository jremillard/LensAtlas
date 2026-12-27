"""US9304292B2/example-5: miniature camera lens, 6 elements, 3.88 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.655, 0.446, (1.5346, 56.2)),  # 1: stop
    (46.196, 0.02, None),
    (3.129, 0.262, (1.6355, 23.9)),
    (1.657, 0.315, None),
    (-523.041, 0.396, (1.5438, 55.8)),  # 5
    (-6.32, 0.494, None),
    (-2.145, 0.729, (1.5438, 55.8)),
    (-0.898, 0.038, None),
    (-2.17, 0.329, (1.6355, 23.9)),
    (-2.779, 0.092, None),  # 10
    (7.749, 0.513, (1.5346, 56.2)),
    (1.096, 0.5, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.514, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.5336, 1.656e-02, 6.433e-03, 1.373e-02, 1.355e-03),
    2: (0.0, -8.518e-03, 5.823e-02, -6.831e-03, -1.486e-02),
    3: (-9.815, -5.808e-02, 1.144e-01, -2.665e-02, -4.342e-02),
    4: (1.423, -1.371e-01, 4.496e-02, 4.462e-02, -7.843e-02),
    5: (0.0, -4.419e-02, -2.949e-02, 1.409e-03, 7.812e-02),
    6: (1.284, -3.032e-02, 2.719e-02, -5.502e-02, 5.765e-02),
    7: (-1.532, -2.683e-03, 5.644e-03, 4.117e-03, 1.675e-03),
    8: (-1.164, 1.251e-01, -9.504e-02, 4.694e-02, -8.551e-03),
    9: (0.1668, -2.86e-02, 1.693e-02, -3.905e-03, -1.162e-03),
    10: (-0.1574, -8.418e-03, 2.701e-04, 4.522e-04, 2.969e-04),
    11: (-1573.0, -4.054e-02, 6.479e-03, 2.626e-04, -7.078e-05),
    12: (-8.511, -3.726e-02, 8.19e-03, -1.343e-03, 6.621e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9304292B2/example-5")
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
