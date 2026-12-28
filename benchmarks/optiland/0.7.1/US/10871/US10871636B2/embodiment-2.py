"""US10871636B2/embodiment-2: miniature camera lens, 6 elements, 3.396 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.396 / 2
HALF_FIELD = 40.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (1.837, 0.215, (1.671, 19.24)),
    (1.256, 0.097, None),
    (2.099, 0.255, (1.801, 34.97)),
    (4.369, 0.045, None),  # 5
    (2.578, 0.462, (1.545, 55.99)),
    (-138.67, 0.505, None),
    (-6.738, 0.397, (1.535, 56.09)),
    (-2.196, 0.401, None),
    (-0.668, 0.219, (1.808, 22.76)),  # 10
    (-0.936, 0.03, None),
    (1.504, 0.949, (1.535, 56.09)),
    (1.492, 0.817, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.4954, -1.5332e-01, 1.806e-01, -2.1e-01, 1.4204e-01, 8.0637e-02, -1.1606e-01, 1.8266e-02),
    3: (-2.6263, -1.6135e-01, 2.0331e-01, -3.6327e-02, -3.2664e-01, 1.1556e-01, 6.2924e-01, -4.6286e-01),
    4: (3.3031, -1.3255e-01, 1.8785e-01, -2.2341e-01, -7.4502e-02, -1.1134e-02, -1.2555e-01, 2.4129e-01),
    5: (-120.28, 1.3283e-01, 4.0999e-02, 9.5824e-02, -2.7686e-01, -2.7193e-01, 3.1437e-01, 1.207e-01),
    6: (5.5826, -8.3282e-02, 2.4249e-01, -3.2756e-01, -5.5633e-02, 1.1223e-01, 1.0231e-01, -1.9937e-01),
    7: (0.0, -9.292e-02, -2.6047e-02, -4.5329e-02, -1.0538e-02, 3.738e-03, 8.4016e-02, -1.2095e-01),
    8: (-30.75, -1.2682e-01, -5.0458e-02, -3.3313e-02, -2.269e-02, 4.9192e-02, 5.0959e-02, -2.2659e-02),
    9: (2.4506, -6.7038e-02, 1.0273e-02, -1.9604e-02, -1.6683e-02, 2.9501e-02, 3.0965e-02, -1.1991e-02),
    10: (-3.1064, -8.4112e-02, -9.5331e-03, -2.0915e-02, 1.0548e-02, 1.2964e-02, -2.681e-04, -7.1602e-03),
    11: (-2.9825, -2.1614e-02, -1.2648e-02, 7.4155e-03, 2.4645e-03, 1.1107e-03, 8.4395e-04, -7.0657e-05),
    12: (-11.75, -1.1638e-01, 1.8144e-02, 9.6839e-04, 1.1979e-04, -2.2866e-05, -2.6954e-05, 3.369e-06),
    13: (-4.5808, -5.585e-02, 1.2784e-02, -2.1394e-03, 1.506e-04, 1.3043e-06, -9.1766e-07, 2.069e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10871636B2/embodiment-2")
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
