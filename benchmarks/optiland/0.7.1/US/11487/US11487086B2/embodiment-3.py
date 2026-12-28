"""US11487086B2/embodiment-3: miniature camera lens, 8 elements, 7.775 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.775 / 1.95
HALF_FIELD = 39.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58, None),  # 1: stop
    (3.492, 0.695, (1.545, 55.81)),
    (4.933, 0.35, None),
    (8.611, 0.289, (1.6701, 19.39)),
    (6.619, 0.106, None),  # 5
    (6.575, 0.696, (1.5661, 37.71)),
    (-9.25, 0.032, None),
    (11.765, 0.415, (1.6701, 19.39)),
    (4.754, 1.079, None),
    (17.85, 0.346, (1.6153, 25.94)),  # 10
    (18.365, 0.626, None),
    (12.606, 0.645, (1.5661, 37.71)),
    (9.741, 0.376, None),
    (2.836, 0.703, (1.545, 55.81)),
    (5.048, 1.809, None),  # 15
    (-4.832, 0.551, (1.545, 55.81)),
    (18.647, 0.375, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.219, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.0415, 2.1158e-03, -5.5031e-04, 6.5406e-04, -6.7028e-04, 4.0388e-04, -1.4797e-04, 3.1941e-05, -3.6985e-06, 1.7614e-07),
    3: (-0.67246, -1.9455e-03, -3.3163e-05, -1.7343e-03, 1.4664e-03, -7.1319e-04, 2.0828e-04, -3.3852e-05, 2.7913e-06, -9.0814e-08),
    4: (3.5342, -1.6572e-02, 5.0875e-03, -1.4093e-02, 1.5168e-02, -9.3422e-03, 3.5972e-03, -8.4616e-04, 1.1065e-04, -6.1502e-06),
    5: (-53.633, 8.6638e-03, -3.2494e-03, -1.3382e-02, 1.5755e-02, -9.1911e-03, 3.314e-03, -7.4071e-04, 9.3221e-05, -5.011e-06),
    6: (6.2458, -2.2228e-03, 7.9345e-03, -1.3313e-02, 9.4553e-03, -3.9694e-03, 1.0165e-03, -1.4874e-04, 9.8053e-06, -6.5796e-08),
    7: (-32.098, 1.8748e-02, -2.3577e-02, 1.5395e-02, -7.0174e-03, 2.1035e-03, -3.9051e-04, 4.4806e-05, -3.8012e-06, 2.3781e-07),
    8: (-30.427, 1.4817e-02, -1.9935e-02, 1.2108e-02, -5.0589e-03, 1.4591e-03, -2.5989e-04, 2.4113e-05, -7.3607e-07, -1.7671e-08),
    9: (0.60047, -8.3927e-03, 2.4168e-03, -1.7567e-03, 9.4805e-04, -2.9143e-04, 5.5498e-05, -6.6436e-06, 4.6028e-07, -1.3964e-08),
    10: (-499.5, 4.9883e-03, -1.0885e-02, 5.2439e-03, -1.8719e-03, 5.0666e-04, -1.0338e-04, 1.4566e-05, -1.2176e-06, 4.4479e-08),
    11: (-248.84, 2.8761e-03, -8.0788e-03, 2.4053e-03, -3.859e-04, 1.871e-05, 3.5814e-06, -5.9293e-07, 3.2529e-08, -6.2145e-10),
    12: (-14.576, 7.3229e-03, -1.1453e-03, -5.5815e-04, 2.5975e-04, -5.6733e-05, 7.0685e-06, -5.023e-07, 1.8833e-08, -2.8782e-10),
    13: (-43.318, -1.2175e-02, 5.4137e-03, -1.7101e-03, 3.4382e-04, -4.7559e-05, 4.3557e-06, -2.4581e-07, 7.6217e-09, -9.8363e-11),
    14: (-6.8605, 1.5227e-02, -6.347e-03, 1.2505e-03, -2.2011e-04, 2.783e-05, -2.1815e-06, 1.0035e-07, -2.486e-09, 2.5625e-11),
    15: (-1.0583, 1.176e-02, -4.4116e-03, 4.5787e-04, -2.2028e-05, 1.8441e-07, 3.7223e-08, -2.2336e-09, 5.763e-11, -5.8979e-13),
    16: (-1.2024, 2.9886e-03, -3.1705e-03, 7.7151e-04, -8.7236e-05, 5.49e-06, -2.0279e-07, 4.3562e-09, -5.0265e-11, 2.4048e-13),
    17: (6.5252, 4.3285e-05, -1.7235e-03, 2.6835e-04, -2.0412e-05, 8.9017e-07, -2.3135e-08, 3.5263e-10, -2.9012e-12, 9.9251e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11487086B2/embodiment-3")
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
