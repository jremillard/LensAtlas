"""US11215793B2/embodiment-3: wide-angle lens, 6 elements, 3.199 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.199 / 2.4
HALF_FIELD = 45.315

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (3.005, 0.22, (1.5445, 55.99)),
    (4.334, 0.035, None),
    (3.504, 0.36, (1.5445, 55.99)),
    (9.654, 0.133, None),  # 5
    (1.701, 0.26, (1.6613, 20.37)),
    (1.948, 0.307, None),
    (-6.365, 0.445, (1.5352, 56.09)),
    (-1.759, 0.209, None),
    (-0.813, 0.376, (1.6713, 19.24)),  # 10
    (-1.643, 0.058, None),
    (1.008, 0.905, (1.5352, 56.09)),
    (1.2, 0.932, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4572, -7.9459e-02, 9.5566e-02, -8.3151e-01, 9.535e-01, 1.6513e+00, -4.4607e+00, 2.1448e+00),
    3: (24.389, 1.5594e-01, -1.9664e-01, -1.4889e+00, -2.5774e-01, 4.7925e+00, -1.2286e+00, -5.3207e+00),
    4: (13.916, 2.6443e-01, -2.6396e-01, -7.4358e-01, -9.6653e-01, 1.7427e+00, 4.4204e+00, -7.6103e+00),
    5: (-25.892, -1.8506e-01, 2.173e-01, -2.9005e-01, -9.3113e-02, 8.7641e-02, -2.4805e-01, 5.1555e-01),
    6: (-5.0322, -1.1571e-01, -5.7374e-02, -1.2887e-01, 8.6681e-02, 2.2414e-01, 1.6429e-01, -2.4036e-01),
    7: (0.77898, -7.2573e-02, -1.4793e-01, -9.8511e-03, 1.1544e-01, 1.9664e-02, -4.3226e-02, -1.1643e-02),
    8: (3.2507, -1.3201e-01, 9.7128e-02, 2.8009e-02, -4.0212e-02, -7.6914e-03, 1.14e-01, -1.1641e-01),
    9: (1.4267, -9.9891e-02, 8.5699e-02, 2.3374e-02, 6.5464e-03, 1.7434e-02, 1.495e-02, 8.8109e-03),
    10: (-5.6548, -3.4299e-02, -6.5081e-03, 2.3423e-02, -1.7278e-02, -1.3378e-02, -2.3086e-03, 6.3503e-03),
    11: (-4.2224, 6.075e-02, -2.025e-02, -2.1281e-03, 8.4323e-04, 3.4769e-04, 9.7169e-05, -5.7876e-05),
    12: (-6.416, -7.527e-02, 1.14e-02, 1.4133e-04, -4.6372e-05, -5.7499e-06, -1.6967e-06, 2.9203e-07),
    13: (-4.0714, -4.6115e-02, 8.8213e-03, -1.1546e-03, 4.9854e-05, 7.9318e-07, 3.2618e-08, 1.9956e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215793B2/embodiment-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
