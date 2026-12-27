"""US11867882B2/embodiment-2: miniature camera lens, 8 elements, 8.277 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.277 / 2.4
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.339, None),  # 1: stop
    (2.929, 1.003, (1.5444, 55.82)),
    (-9.794, 0.079, None),
    (130.17, 0.322, (1.661, 20.53)),
    (-31.503, 0.073, None),  # 5
    (-12.106, 0.443, (1.5444, 55.82)),
    (-14.644, 0.094, None),
    (-4.073, 0.288, (1.64, 23.54)),
    (8.665, 0.117, None),
    (2.297, 0.865, (1.5661, 37.71)),  # 10
    (2.185, 1.268, None),
    (-13.023, 0.593, (1.5444, 55.82)),
    (-8.111, 0.356, None),
    (-7.623, 0.881, (1.661, 20.53)),
    (-5.354, 0.261, None),  # 15
    (4.163, 0.578, (1.5346, 55.69)),
    (2.642, 0.728, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.551, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.29657, -5.7611e-04, 1.1205e-04, -3.9576e-04, 5.3437e-04, -5.3511e-04, 3.3226e-04, -1.1821e-04, 2.2564e-05, -1.7633e-06),
    3: (-55.944, 8.6986e-03, -9.4682e-03, 6.7921e-03, -2.159e-03, 4.0322e-04, -1.559e-04, 7.464e-05, -1.3812e-05, 5.7633e-07),
    4: (-88.744, 1.612e-02, -1.9979e-02, 9.9088e-03, -3.5645e-03, 4.0531e-03, -4.0346e-03, 1.9196e-03, -4.3127e-04, 3.7255e-05),
    5: (56.92, 2.3227e-02, -4.0208e-02, 2.7823e-02, -1.0336e-02, 5.0811e-03, -4.4753e-03, 2.3411e-03, -5.7544e-04, 5.359e-05),
    6: (-99.0, 7.7013e-03, -3.5708e-02, 4.662e-02, -3.0398e-02, 1.1859e-02, -2.235e-03, -2.1737e-04, 1.9958e-04, -2.882e-05),
    7: (55.077, -3.2163e-02, -8.3658e-03, 5.0279e-02, -5.6155e-02, 3.4246e-02, -1.0765e-02, 7.0158e-04, 4.9467e-04, -9.7971e-05),
    8: (-14.622, 6.4322e-02, -6.0857e-02, 4.8552e-02, -2.3613e-02, 1.679e-03, 7.3981e-03, -5.7242e-03, 1.8844e-03, -2.3969e-04),
    9: (30.213, 2.6397e-02, 8.6556e-02, -2.084e-01, 3.0996e-01, -3.1332e-01, 2.1471e-01, -9.5063e-02, 2.4463e-02, -2.7747e-03),
    10: (-12.523, 2.2454e-02, 2.4611e-02, -7.4506e-02, 1.2354e-01, -1.2909e-01, 8.8106e-02, -3.7979e-02, 9.3864e-03, -1.0139e-03),
    11: (-7.1555, 6.6472e-02, -4.1734e-02, 3.8133e-02, -3.4095e-02, 2.7158e-02, -1.6463e-02, 6.7613e-03, -1.6308e-03, 1.7192e-04),
    12: (45.077, 8.6426e-03, -1.7553e-02, 2.0313e-02, -1.7318e-02, 1.0517e-02, -4.346e-03, 1.1497e-03, -1.7448e-04, 1.1544e-05),
    13: (7.2404, 4.3903e-02, -5.9332e-02, 4.6458e-02, -2.6122e-02, 1.0444e-02, -2.8647e-03, 5.0587e-04, -5.1374e-05, 2.2562e-06),
    14: (-80.15, 4.2134e-02, -6.1721e-02, 4.1448e-02, -2.106e-02, 7.8518e-03, -2.0861e-03, 3.6985e-04, -3.8903e-05, 1.8301e-06),
    15: (1.2529, 4.6149e-02, -4.6287e-02, 2.6067e-02, -1.0445e-02, 2.955e-03, -5.7958e-04, 7.4764e-05, -5.6677e-06, 1.901e-07),
    16: (-11.526, -2.9945e-02, -4.061e-03, 6.2445e-03, -2.2693e-03, 4.6199e-04, -5.7486e-05, 4.3324e-06, -1.8212e-07, 3.2828e-09),
    17: (-10.75, -2.4831e-02, 1.4357e-03, 1.0966e-03, -4.2256e-04, 7.8808e-05, -8.9275e-06, 6.4504e-07, -2.7991e-08, 5.5069e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11867882B2/embodiment-2")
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
