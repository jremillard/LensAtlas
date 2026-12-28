"""US10962741B2/embodiment-3: miniature camera lens, 6 elements, 3.663 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.663 / 2.08
HALF_FIELD = 38.685

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.84, 0.215, (1.9591, 17.47)),
    (1.438, 0.035, None),
    (1.49, 0.515, (1.5445, 55.99)),
    (4.807, 0.099, None),  # 5
    (1.85, 0.239, (1.603, 65.44)),
    (2.767, 0.434, None),
    (-3.855, 0.337, (1.5352, 56.09)),
    (-2.362, 0.356, None),
    (-0.875, 0.253, (1.6613, 20.37)),  # 10
    (-1.089, 0.035, None),
    (1.863, 1.046, (1.5352, 56.09)),
    (1.362, 0.826, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3608, -1.017e-01, 5.0427e-02, -6.6028e-02, -8.2144e-03, 2.3162e-02, 7.2009e-02, -6.3897e-02),
    3: (-2.2371, -1.3068e-01, 1.834e-01, -9.5951e-02, -2.9742e-01, 2.0268e-01, 5.0769e-01, -4.4459e-01),
    4: (1.0998, -2.1063e-01, 2.6209e-01, -2.6759e-01, -1.9551e-01, 2.0449e-01, 2.7548e-01, -2.6856e-01),
    5: (-120.0, -1.3189e-01, 4.1579e-02, -1.1474e-02, -3.173e-03, -4.6608e-02, -1.1492e-01, 2.2023e-01),
    6: (-3.7055, -1.9207e-01, 1.3371e-02, -5.9417e-02, 5.1814e-02, -3.2978e-03, -5.3917e-02, 1.1513e-01),
    7: (0.47219, -6.8837e-02, -1.5373e-01, 5.0756e-02, 8.3424e-02, -8.0934e-02, -1.0009e-01, 8.6244e-02),
    8: (0.0, -2.1699e-01, 1.3993e-02, -1.1594e-01, -4.5485e-02, 4.9554e-02, 8.508e-02, -5.0143e-02),
    9: (3.6624, -1.7377e-01, 2.5116e-02, 3.241e-02, -2.7327e-02, -4.8056e-03, 2.0893e-02, 4.6953e-02),
    10: (-4.6973, -8.6354e-02, -1.4178e-02, -1.3371e-02, 1.6181e-02, 3.7075e-03, -5.4067e-03, -1.6163e-03),
    11: (-3.7961, -2.6069e-03, -2.9627e-02, 2.9526e-03, 3.4855e-03, 1.2304e-03, 6.1866e-04, -5.5789e-04),
    12: (-14.977, -1.0809e-01, 2.0407e-02, 5.506e-04, -6.448e-05, -6.189e-05, -2.2891e-05, 5.5702e-06),
    13: (-6.2462, -4.1262e-02, 8.5811e-03, -1.4085e-03, 9.5524e-05, -1.5868e-06, -2.7477e-07, 1.4913e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10962741B2/embodiment-3")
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
