"""US11204485B2/embodiment-1: miniature camera lens, 6 elements, 3.94 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 2
HALF_FIELD = 37.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.381, None),  # 1: stop
    (1.571, 0.485, (1.5462, 55.95)),
    (1.847, 0.07, None),
    (1.468, 0.256, (1.669, 20.41)),
    (1.355, 0.188, None),  # 5
    (4.438, 0.458, (1.5462, 55.95)),
    (4.272, 0.021, None),
    (3.451, 0.327, (1.5697, 37.71)),
    (-19.837, 0.521, None),
    (14.83, 0.3, (1.5462, 55.95)),  # 10
    (-4.38, 0.886, None),
    (-3.551, 0.377, (1.5464, 56.04)),
    (3.347, 0.35, None),
    (INF, 0.21, (1.5187, 64.17)),
    (INF, 0.186, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.62585, -1.0412e-02, 3.1247e-02, -1.4718e-01, 3.075e-01, -2.9674e-01, 1.7117e-01, -3.6898e-02),
    3: (-20.719, -7.5328e-02, 3.4967e-01, -4.7021e-01, 5.5719e-01, -1.0409e-01, 4.0508e-01, -5.4542e-01),
    4: (-5.8459, -3.9339e-01, 7.0653e-01, -6.3646e-01, 3.1027e-01, 1.9568e-01, -2.56e-02, -3.3667e-01),
    5: (-3.4241, -1.5647e-01, 4.0635e-01, -4.8483e-01, 8.3462e-01, -1.1626e+00, 9.0747e-01, -4.3447e-01),
    6: (10.409, -2.0078e-02, -2.7486e-02, 4.7697e-01, -1.2531e+00, 1.4279e+00, -6.9993e-01, 2.1907e-02),
    7: (-162.34, -4.175e-01, 4.8202e-02, 1.7123e+00, -3.1643e+00, 2.4406e+00, -9.4938e-01, 1.7746e-01),
    8: (-31.546, -7.2334e-01, 7.8885e-01, -1.1378e-01, 4.0159e-01, -1.7806e+00, 1.9575e+00, -6.735e-01),
    9: (-709.5, -2.5226e-01, 6.5651e-02, 3.4301e-01, -5.4743e-01, 3.3455e-01, -2.3075e-02, -9.5618e-03),
    10: (-6498.6, -3.3274e-02, -1.3173e-01, -5.6676e-02, 2.9428e-01, -3.0722e-01, 1.328e-01, -1.9045e-02),
    11: (-34.926, -8.27e-02, -1.1409e-02, -7.9886e-02, 1.2829e-01, -7.5758e-02, 1.7282e-02, -7.3581e-04),
    12: (1.7146, -3.1698e-01, 1.24e-01, 3.337e-03, -1.4811e-02, 3.9412e-03, -5.2606e-04, -4.3035e-05),
    13: (-68.131, -2.1199e-01, 1.2878e-01, -5.3721e-02, 1.5206e-02, -2.7243e-03, 2.5771e-04, -9.0118e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11204485B2/embodiment-1")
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
