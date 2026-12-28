"""US10466446B2/embodiment-3: miniature camera lens, 6 elements, 4.151 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.151 / 2.2
HALF_FIELD = 43.005

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.993, 0.467, (1.5449, 55.93)),
    (7.311, 0.04, None),
    (5.334, 0.215, (1.6613, 20.37)),
    (4.198, 0.432, None),  # 5
    (-4.065, 0.21, (1.6713, 19.24)),
    (-14.306, 0.081, None),
    (5.923, 0.375, (1.7738, 47.17)),
    (67.347, 0.745, None),
    (12.437, 0.671, (1.5352, 56.09)),  # 10
    (-2.313, 0.871, None),
    (-1.769, 0.25, (1.5352, 56.09)),
    (6.78, 0.133, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.5007e-03, -7.4386e-03, 1.6979e-04, -4.1857e-03, -1.522e-02, 5.2374e-03, 0.0),
    3: (0.0, -4.727e-02, -4.1885e-03, 1.0337e-02, -1.6808e-02, -5.7291e-03, -1.7464e-04, 6.3916e-03),
    4: (-28.39, -2.7018e-02, 7.2456e-03, 2.109e-02, 1.2214e-02, -2.6788e-03, -3.1999e-03, 1.8672e-03),
    5: (0.0, -2.1097e-02, 6.3431e-03, 1.7298e-02, 4.8833e-03, 8.9063e-03, 5.943e-03, -4.5413e-03),
    6: (10.955, -8.8616e-03, -1.0323e-02, -3.1899e-03, 8.3294e-03, 6.0358e-03, 4.7918e-03, 4.0101e-03),
    7: (125.14, -4.6871e-02, 3.8734e-02, 5.4849e-03, -9.6882e-03, 6.8643e-03, -3.5631e-03, 1.4961e-03),
    8: (0.0, -9.9306e-02, 4.4401e-02, -1.9112e-03, -1.1286e-03, 7.5362e-05, 5.1911e-05, 2.4244e-05),
    9: (0.0, -6.7765e-02, 8.6781e-03, -9.6521e-04, 3.1346e-03, -3.1014e-04, 1.982e-04, -2.1373e-05),
    10: (24.914, -2.6512e-02, 5.9467e-03, -3.2881e-03, 2.6038e-04, -2.6597e-07, 2.6519e-06, 7.7979e-07),
    11: (-0.32482, 2.0998e-02, 5.0829e-03, -1.7666e-03, 2.661e-04, -5.4342e-06, -9.9833e-07, -1.0683e-07),
    12: (-2.9967, -4.1653e-02, 7.732e-03, 1.1328e-04, -6.3583e-05, -5.7956e-06, 1.2832e-06, -5.2429e-08),
    13: (3.6329, -3.1659e-02, 3.1372e-03, -2.1817e-04, 5.915e-06, -4.8362e-06, 8.1738e-07, -4.1615e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10466446B2/embodiment-3")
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
