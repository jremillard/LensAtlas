"""US11378777B2/embodiment-3: miniature camera lens, 6 elements, 3.779 mm, f/2.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.779 / 2.14
HALF_FIELD = 40.555

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (3.92, 0.276, (1.5449, 55.93)),
    (5.272, 0.03, None),
    (1.774, 0.25, (1.651, 21.51)),
    (1.673, 0.2, None),  # 5
    (7.08, 0.24, (1.6713, 19.24)),
    (3.326, 0.045, None),
    (2.74, 0.561, (1.5439, 55.95)),
    (-7.07, 1.072, None),
    (-8.982, 0.532, (1.5449, 55.93)),  # 10
    (-1.103, 0.317, None),
    (-18.934, 0.41, (1.5449, 55.93)),
    (1.117, 1.047, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.65073, 5.836e-02, 1.175e-01, -2.2393e-01, -6.3614e-01, 2.7976e+00, -3.4987e+00, 1.5031e+00),
    3: (-1.0039, 6.8186e-02, -8.3361e-02, -2.951e-01, 1.8503e+00, -3.8668e+00, 3.6863e+00, -1.342e+00),
    4: (-0.195, -1.4525e-01, -1.0357e-01, 1.2689e-01, -6.2696e-02, -1.2048e-01, 1.6302e-01, -9.7454e-02),
    5: (-0.66794, -1.541e-01, -2.8416e-02, -2.1314e-02, 1.9798e-02, -1.7376e-02, -2.0442e-02, 1.245e-02),
    6: (-54.021, -3.0924e-02, -4.7035e-02, -1.7136e-02, -5.3923e-03, 3.1645e-03, 4.1749e-03, -9.6304e-03),
    7: (-3.8553, -5.5491e-02, -8.5767e-03, -7.4896e-04, 2.0191e-03, 2.8885e-04, -2.8665e-03, -6.7581e-04),
    8: (-4.4358, -3.285e-02, 8.2787e-03, -2.5073e-03, 1.2729e-03, 1.18e-03, -1.309e-03, 2.8726e-04),
    9: (-2.6174, -3.1403e-02, -9.3213e-03, -3.2872e-03, 4.3878e-03, -1.8952e-04, 4.9754e-04, 1.8452e-04),
    10: (-0.90987, -2.6983e-02, 7.5245e-03, 2.606e-03, -7.6612e-04, -5.9665e-04, -7.1511e-05, 7.5159e-05),
    11: (-4.0797, -4.1012e-02, 2.5625e-02, 2.3198e-03, -6.9856e-04, -3.0522e-04, -4.467e-05, 2.5926e-05),
    12: (0.0, -1.0801e-02, -1.921e-03, 1.2053e-03, -1.3613e-05, -1.6906e-05, -2.051e-06, 3.6486e-07),
    13: (-5.8386, -2.4302e-02, 3.7634e-03, -3.4838e-04, -1.4537e-06, 2.311e-06, -1.8974e-08, -1.1799e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11378777B2/embodiment-3")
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
