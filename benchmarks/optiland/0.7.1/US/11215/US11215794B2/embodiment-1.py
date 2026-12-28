"""US11215794B2/embodiment-1: wide-angle lens, 6 elements, 3.164 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.164 / 2.75
HALF_FIELD = 45.395

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.232, 0.24, (1.5445, 55.99)),
    (1.343, 0.105, None),
    (7.94, 0.42, (1.5445, 55.99)),
    (-1.607, 0.033, None),  # 5
    (-25.59, 0.293, (1.6613, 20.37)),
    (-24.164, 0.318, None),
    (-0.958, 0.967, (1.5352, 56.09)),
    (-1.664, 0.034, None),
    (-1.4, 0.242, (1.6713, 19.24)),  # 10
    (-2.643, 0.043, None),
    (0.99, 0.841, (1.5352, 56.09)),
    (1.411, 0.989, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.3578, -1.0462e-02, 2.0931e+00, -1.1499e+01, -3.2238e+01, 4.3321e+02, -1.343e+03, 1.3781e+03),
    3: (2.8415, 5.6462e-02, -1.8929e+00, 8.725e+00, -2.0199e+01, -1.6857e+01, 1.3812e+02, -2.0103e+02),
    4: (38.64, 1.6411e-01, -5.6774e-01, 3.4487e+00, 2.861e+00, -3.2309e+00, -3.7318e+01, 4.2298e+01),
    5: (2.0434, -2.5885e-01, 1.4347e-01, 3.2363e+00, -6.9023e+00, -1.2424e+01, 7.7694e+01, -7.2511e+01),
    6: (0.0, -3.1971e-01, -4.4881e-02, 5.4751e-01, -1.2091e+00, -3.8174e+00, 1.898e+01, -3.2301e+01),
    7: (0.0, -3.8948e-02, -4.4311e-01, 1.8304e-01, 4.5968e-01, -2.2513e-01, -1.6649e+00, 1.9365e+00),
    8: (-2.3116, -1.4482e-01, -1.0651e-01, -1.3501e-01, 1.0438e-01, 8.2364e-01, 1.0225e+00, -1.5792e+00),
    9: (0.78595, -1.246e-01, 6.0787e-02, 8.0789e-03, 3.2044e-04, -1.4691e-03, 2.9865e-03, 6.3391e-03),
    10: (-14.534, -7.5082e-02, -2.7654e-02, 1.1757e-02, -1.9632e-03, -4.4921e-03, -1.1367e-03, 1.3099e-03),
    11: (-2.8371, 3.4322e-02, -1.3138e-02, -2.4129e-03, 1.4646e-04, 2.6866e-04, 3.3631e-05, -1.9419e-05),
    12: (-6.0576, -4.4214e-02, 7.9291e-03, -2.2089e-04, -5.7001e-05, -2.9139e-06, 6.5104e-07, 8.7456e-09),
    13: (-3.6778, -3.5756e-02, 3.3763e-03, -1.8137e-04, 3.2771e-05, -2.3926e-06, -2.159e-07, 1.305e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215794B2/embodiment-1")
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
