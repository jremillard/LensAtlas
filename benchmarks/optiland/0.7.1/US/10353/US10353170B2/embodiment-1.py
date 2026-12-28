"""US10353170B2/embodiment-1: miniature camera lens, 6 elements, 4.323 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.323 / 2.2
HALF_FIELD = 42.155

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.949, 0.457, (1.713, 53.87)),
    (6.71, 0.049, None),
    (6.602, 0.266, (1.6448, 22.44)),
    (3.13, 0.393, None),  # 5
    (-12.282, 0.682, (1.713, 53.87)),
    (-4.51, 0.342, None),
    (-3.952, 0.3, (1.6355, 23.97)),
    (-12.14, 0.378, None),
    (3.159, 0.549, (1.5352, 56.12)),  # 10
    (-12.439, 0.821, None),
    (-1.463, 0.258, (1.5352, 56.12)),
    (-9.497, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.50491, 1.8285e-03, -6.4913e-03, -1.9175e-02, 2.9318e-04, -9.4304e-03, 5.7013e-03, -6.9525e-03),
    3: (13.95, -1.2968e-01, 9.0245e-02, -3.3914e-02, -3.3101e-02, 7.3818e-03, 3.9237e-03, -2.9148e-03),
    4: (30.807, -1.514e-01, 1.9021e-01, -5.6399e-02, -2.6808e-02, 7.0596e-03, 1.0402e-02, -6.6029e-03),
    5: (5.4925, -3.1949e-02, 7.1443e-02, -2.9055e-02, 1.793e-02, -3.3517e-02, 4.3049e-02, -1.8766e-02),
    6: (0.0, -5.7397e-02, -1.2553e-02, -1.2834e-02, -1.0983e-02, 3.4461e-02, -1.9467e-02, 1.7201e-02),
    7: (-24.03, -6.6996e-02, -1.5441e-02, 1.0186e-02, 6.0504e-03, -1.3139e-02, 9.3432e-03, -1.1285e-03),
    8: (-38.977, -1.2933e-01, 7.1889e-02, -1.3392e-02, -1.2624e-04, 2.5446e-03, -1.2748e-03, 1.1224e-04),
    9: (-84.169, -1.1948e-01, 5.9831e-02, -1.2735e-03, -2.1464e-03, -3.2458e-04, 1.1417e-04, -8.9445e-07),
    10: (-3.4071, -6.5264e-02, 2.9536e-03, 1.5585e-04, -9.7735e-04, 5.8822e-04, -1.9184e-04, 2.0501e-05),
    11: (0.0, 2.3873e-02, -2.9346e-02, 9.078e-03, -1.5879e-03, 1.6702e-04, -1.6913e-05, 1.1235e-06),
    12: (-1.7253, 2.2075e-02, -1.5708e-02, 5.8165e-03, -9.9039e-04, 8.9638e-05, -4.2311e-06, 8.4171e-08),
    13: (-13.143, 4.5548e-03, -8.3203e-03, 2.651e-03, -5.117e-04, 5.2733e-05, -2.6542e-06, 5.9778e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10353170B2/embodiment-1")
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
