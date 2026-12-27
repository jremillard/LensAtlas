"""US11880019B2/embodiment-1: miniature camera lens, 8 elements, 5.229 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.229 / 2
HALF_FIELD = 25.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.503, None),  # 1: stop
    (1.743, 0.638, (1.5444, 55.82)),
    (11.418, 0.05, None),
    (5.288, 0.2, (1.5444, 55.82)),
    (9.39, 0.052, None),  # 5
    (20.433, 0.234, (1.6701, 19.39)),
    (3.684, 0.166, None),
    (-18563.854, 0.284, (1.5444, 55.82)),
    (18.656, 0.245, None),
    (4.951, 0.362, (1.64, 23.54)),  # 10
    (6.092, 0.337, None),
    (-11.021, 0.266, (1.6701, 19.39)),
    (-9.028, 0.321, None),
    (-14.06, 0.26, (1.5444, 55.82)),
    (-5.18, 0.775, None),  # 15
    (-3.255, 0.442, (1.5346, 55.69)),
    (8.392, 0.275, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.98966, 1.7462e-02, -9.5211e-03, 6.5829e-02, -1.7257e-01, 2.687e-01, -2.5901e-01, 1.4976e-01, -4.7543e-02, 6.313e-03),
    3: (24.928, 7.9194e-03, -1.4567e-03, -1.9017e-03, -9.3442e-04, -5.257e-04, -1.9437e-04, 2.6754e-04, 4.811e-06, 9.9602e-06),
    4: (0.51019, 2.5174e-03, -4.9857e-03, -5.1148e-03, -1.9918e-03, 4.5003e-04, 1.0677e-03, 4.7039e-04, 1.1895e-05, 1.3373e-05),
    5: (-149.2, -5.0887e-02, 1.907e-01, -4.0959e-01, 6.3048e-01, -7.2469e-01, 6.2353e-01, -3.5679e-01, 1.1558e-01, -1.5724e-02),
    6: (-794.67, -5.7401e-02, 2.9265e-01, -6.0919e-01, 9.3828e-01, -1.0607e+00, 9.0366e-01, -5.2807e-01, 1.7869e-01, -2.5992e-02),
    7: (2.9327, -3.8025e-02, 2.1026e-01, -4.6982e-01, 1.0119e+00, -1.7142e+00, 2.2801e+00, -1.956e+00, 9.0421e-01, -1.7182e-01),
    8: (1000.0, 1.5657e-02, 1.6982e-01, -3.6566e-01, 9.1374e-01, -1.442e+00, 1.6008e+00, -1.1501e+00, 4.5021e-01, -6.9539e-02),
    9: (192.32, -5.359e-03, 1.2145e-01, -2.0241e-02, -3.0425e-01, 1.3771e+00, -2.9733e+00, 3.5598e+00, -2.233e+00, 5.7394e-01),
    10: (-30.339, -1.1897e-01, 9.0695e-02, -3.6841e-01, 1.3524e+00, -3.222e+00, 4.9176e+00, -4.5924e+00, 2.3751e+00, -5.2333e-01),
    11: (-41.179, -1.2836e-01, 4.5648e-02, -3.2693e-01, 1.1064e+00, -2.2353e+00, 2.7733e+00, -2.0689e+00, 8.4784e-01, -1.4731e-01),
    12: (-19.793, -8.7291e-02, -2.23e-01, 8.1785e-01, -2.3362e+00, 4.2603e+00, -4.887e+00, 3.3841e+00, -1.2891e+00, 2.0782e-01),
    13: (7.5045, -7.1885e-02, -1.0353e-01, 2.7921e-01, -4.6351e-01, 5.4658e-01, -4.344e-01, 2.1258e-01, -5.5812e-02, 5.8728e-03),
    14: (-990.62, -1.0933e-01, -5.8309e-02, 3.1207e-02, 8.7659e-02, -1.9198e-01, 1.928e-01, -1.1054e-01, 3.3356e-02, -3.9723e-03),
    15: (5.2484, -1.0145e-02, -1.2089e-01, 1.4594e-01, -1.2082e-01, 7.5573e-02, -3.2128e-02, 8.0691e-03, -1.0177e-03, 5.4979e-05),
    16: (-1.9974, -7.6926e-02, 2.6402e-02, -3.1751e-03, 4.4823e-04, -1.0986e-04, 3.0332e-05, -3.9448e-06, 6.613e-08, 1.9135e-09),
    17: (-166.59, -6.2214e-02, 1.764e-02, -4.067e-03, 7.4975e-04, -1.415e-04, 2.5915e-05, -2.9883e-06, 1.9534e-07, -5.2405e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11880019B2/embodiment-1")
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
