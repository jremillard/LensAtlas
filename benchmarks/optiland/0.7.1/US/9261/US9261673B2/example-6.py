"""US9261673B2/example-6: miniature camera lens, 7 elements, 8.4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.4 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.658, 1.1, (1.5346, 56.1)),  # 1
    (-53.073, -0.069, None),
    (INF, 0.106, None),  # 3: stop
    (16.879, 0.38, (1.6355, 24)),
    (6.417, 0.076, None),  # 5
    (9.768, 0.933, (1.5346, 56.1)),
    (-10.747, 2.035, None),
    (-3.282, 0.515, (1.5346, 56.1)),
    (-3.135, 0.03, None),
    (-49.303, 0.923, (1.6355, 24)),  # 10
    (-27.983, 0.694, None),
    (8.841, 1.211, (1.6355, 24)),
    (5.141, 0.767, None),
    (5.521, 1.198, (1.5346, 56.1)),
    (3.529, 0.68, None),  # 15
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.156e-03, -5.223e-05, -5.968e-05, 1.006e-05, 6.018e-08, -3.837e-08, -6.205e-09),
    2: (0.0, 1.712e-02, -1.648e-02, 5.7e-03, -9.584e-04, 3.864e-05, 9.17e-06, -9.202e-07),
    4: (0.0, 1.915e-02, -2.128e-02, 7.442e-03, -1.369e-03, 7.994e-05, 1.026e-05, -1.252e-06),
    5: (0.0, 1.316e-02, -1.21e-02, 2.743e-03, -3.303e-04, 1.025e-05, 1.712e-06, 1.496e-08),
    6: (0.0, 1.443e-02, -7.325e-03, 1.468e-03, -1.653e-04, 9.429e-06, 3.314e-07, -5.385e-08),
    7: (0.0, -2.92e-03, -6.142e-04, 2.006e-04, -1.681e-05, -5.885e-07, -3.186e-07, 1.411e-08),
    8: (0.0, -5.868e-03, 4.981e-04, 1.644e-04, -3.745e-05, 3.196e-07, 2.464e-07, 1.89e-08),
    9: (0.0, -2.778e-03, 5.034e-04, -1.365e-06, 3.204e-07, -1.817e-06, 6.919e-08, 2.64e-08),
    10: (0.0, -2.145e-03, -7.136e-04, -7.507e-05, 4.838e-06, -8.803e-07, -5.411e-08, -3.818e-09),
    11: (0.0, -1.111e-03, -4.709e-04, 1.734e-06, -1.459e-06, 5.712e-08, 7.257e-09, 2.782e-10),
    12: (0.0, -4.802e-03, 2.466e-05, -1.921e-07, 1.754e-07, 5.647e-09, 6.112e-10, -6.96e-11),
    13: (0.0, -6.235e-03, 6.105e-05, 2.172e-06, -1.096e-07, 3.182e-09, -5.783e-11, -4.904e-12),
    14: (0.0, -1.286e-02, 4.059e-04, -7.829e-07, 4.146e-08, -4.337e-09, -4.785e-10, 1.473e-11),
    15: (-3.781, -5.334e-03, 2.322e-04, -9.022e-06, 1.882e-07, 9.396e-09, -5.765e-10, 8.14e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261673B2/example-6")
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
