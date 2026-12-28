"""US11774726B2/embodiment-1: miniature camera lens, 6 elements, 7.892 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.892 / 2
HALF_FIELD = 23.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.082, None),  # 1: stop
    (2.197, 1.375, (1.5267, 76.6)),
    (-61.236, 0.173, None),
    (18.237, 0.35, (1.5661, 37.71)),
    (7.812, 0.354, None),  # 5
    (-4.545, 0.35, (1.6153, 25.94)),
    (27.488, 0.355, None),
    (8.692, 0.35, (1.67, 19.39)),
    (14.552, 1.715, None),
    (13.15, 0.35, (1.5444, 55.82)),  # 10
    (4.311, 0.164, None),
    (-399.766, 0.924, (1.6701, 19.39)),
    (1998.828, 0.25, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.57, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.3824e-03, -4.3037e-05, -5.9113e-04, 6.3428e-04, -4.6174e-04, 1.8475e-04, -4.3677e-05, 5.4201e-06, -3.1431e-07),
    3: (-82.275, 2.5553e-02, -1.1368e-02, 3.4591e-03, -9.2105e-04, 1.8015e-04, -2.1438e-05, 1.4414e-06, -5.0423e-08, 7.1542e-10),
    4: (98.772, 3.0214e-02, -1.3468e-02, 8.1355e-03, -6.1065e-03, 4.9426e-03, -2.6489e-03, 8.3916e-04, -1.3722e-04, 8.8778e-06),
    5: (6.2008, -1.203e-03, 8.4432e-03, 1.7108e-02, -3.7157e-02, 4.3949e-02, -2.8529e-02, 9.5704e-03, -1.198e-03, -5.3831e-05),
    6: (7.2963, 1.7335e-02, 9.1448e-02, -1.1679e-01, 1.1127e-01, -7.8477e-02, 3.8089e-02, -1.1483e-02, 1.8495e-03, -1.1794e-04),
    7: (-79.723, -2.6113e-02, 1.2752e-01, -1.6961e-01, 1.8511e-01, -1.6929e-01, 1.0991e-01, -4.5289e-02, 1.0175e-02, -9.2742e-04),
    8: (31.201, -1.4171e-01, 4.1188e-02, -5.2585e-03, -4.6289e-02, 7.4809e-02, -7.1839e-02, 4.3567e-02, -1.5575e-02, 2.4317e-03),
    9: (60.407, -8.6024e-02, 1.0792e-02, 3.7385e-02, -7.5941e-02, 8.0556e-02, -5.0884e-02, 1.9087e-02, -3.8181e-03, 3.0835e-04),
    10: (-31.211, -4.6344e-02, -1.4698e-02, 1.0627e-02, -2.0874e-03, 6.7628e-05, 3.6076e-05, -5.9427e-06, 3.724e-07, -8.5853e-09),
    11: (0.084386, -3.4928e-02, -1.5135e-02, 1.1961e-02, -4.3086e-03, 9.2589e-04, -1.2172e-04, 9.4443e-06, -3.925e-07, 6.6942e-09),
    12: (-99.0, -1.5376e-02, 8.343e-03, -2.7719e-03, 3.7979e-04, -2.5947e-05, 9.8146e-07, -2.101e-08, 2.392e-10, -1.1291e-12),
    13: (99.0, -3.2157e-02, 6.8847e-03, 2.0883e-04, -4.7848e-04, 1.021e-04, -1.0021e-05, 4.2509e-07, 5.2384e-10, -4.0749e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11774726B2/embodiment-1")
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
