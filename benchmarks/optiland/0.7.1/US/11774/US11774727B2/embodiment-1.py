"""US11774727B2/embodiment-1: miniature camera lens, 8 elements, 6.694 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.694 / 2.8
HALF_FIELD = 26.645

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.009, None),  # 1: stop
    (1.637, 0.715, (1.5444, 55.82)),
    (30.376, 0.032, None),
    (9.58, 0.233, (1.67, 19.39)),
    (16.572, 0.075, None),  # 5
    (-10.126, 0.23, (1.5444, 55.82)),
    (4.596, 0.117, None),
    (8.889, 0.23, (1.5444, 55.82)),
    (-7.93, 0.03, None),
    (-4.392, 0.256, (1.661, 20.53)),  # 10
    (7.681, 0.085, None),
    (8.566, 1.074, (1.67, 19.39)),
    (9.482, 0.128, None),
    (-23.446, 0.482, (1.5444, 55.82)),
    (9.611, 0.406, None),  # 15
    (11.275, 1.8, (1.5844, 28.22)),
    (13.511, 0.201, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.704, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36143, 1.1852e-02, -5.2187e-04, 2.2923e-02, -8.6766e-02, 1.9439e-01, -2.708e-01, 2.2699e-01, -1.0545e-01, 2.0955e-02),
    3: (57.947, -6.9011e-02, 2.4127e-01, -3.5561e-01, -1.2343e-01, 1.2847e+00, -2.0696e+00, 1.6446e+00, -6.7898e-01, 1.1907e-01),
    4: (34.032, -7.1677e-02, 2.4174e-01, -2.2641e-01, -4.553e-01, 1.574e+00, -1.8469e+00, 9.7294e-01, -1.7894e-01, -9.4272e-03),
    5: (-84.133, 4.5158e-03, -1.8529e-01, 1.2606e+00, -3.7157e+00, 6.0955e+00, -5.625e+00, 2.6158e+00, -3.9549e-01, -4.7456e-02),
    6: (-41.14, 5.6382e-02, -6.7378e-01, 3.2376e+00, -9.3402e+00, 1.7496e+01, -2.1316e+01, 1.6508e+01, -7.437e+00, 1.4994e+00),
    7: (-52.871, 1.4357e-01, -8.4531e-01, 3.4446e+00, -1.0769e+01, 2.3399e+01, -3.3994e+01, 3.1102e+01, -1.5905e+01, 3.4199e+00),
    8: (-99.0, -2.5243e-02, -3.7778e-01, 2.2246e+00, -9.3982e+00, 2.4992e+01, -4.163e+01, 4.0873e+01, -2.0956e+01, 4.1254e+00),
    9: (56.809, -2.0145e-01, 9.8535e-01, -6.0884e-01, -1.5341e+01, 7.2774e+01, -1.5636e+02, 1.7962e+02, -1.0622e+02, 2.5264e+01),
    10: (-16.892, -1.0104e-01, 9.7325e-01, -2.5233e+00, -5.1277e+00, 4.3568e+01, -1.0669e+02, 1.303e+02, -8.0313e+01, 1.9832e+01),
    11: (0.98184, -9.2368e-02, 4.928e-01, -2.3693e+00, 6.5023e+00, -1.0575e+01, 1.0616e+01, -6.433e+00, 2.1414e+00, -2.9901e-01),
    12: (41.537, -2.2539e-01, 2.9925e-01, -8.7778e-01, 1.9688e+00, -2.6867e+00, 2.3315e+00, -1.3017e+00, 4.2788e-01, -6.2444e-02),
    13: (32.003, -7.8876e-02, 8.9231e-02, -8.3022e-02, 9.0511e-02, -7.7221e-02, 4.2325e-02, -1.4026e-02, 2.5461e-03, -1.9332e-04),
    14: (-10.348, -7.3654e-02, 1.6036e-01, -1.6988e-01, 1.2621e-01, -7.0352e-02, 2.82e-02, -7.2977e-03, 1.0599e-03, -6.4934e-05),
    15: (-99.0, -5.4345e-02, 1.1359e-01, -1.0019e-01, 5.1622e-02, -1.7225e-02, 3.7761e-03, -5.2552e-04, 4.204e-05, -1.4681e-06),
    16: (-11.857, -5.6851e-02, 4.0324e-02, -1.8026e-02, 5.7478e-03, -1.3188e-03, 2.116e-04, -2.2444e-05, 1.3944e-06, -3.7903e-08),
    17: (-8.6078, -2.5334e-02, 4.476e-03, -4.1878e-04, -1.5966e-04, 7.633e-05, -1.5499e-05, 1.7346e-06, -1.0302e-07, 2.501e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11774727B2/embodiment-1")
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
