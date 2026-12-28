"""US9658435B2/example-1: miniature camera lens, 6 elements, 3.02 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.02 / 2.4
HALF_FIELD = 37.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.078, None),  # 1: stop
    (1.6373, 0.471, (1.544, 55.57)),
    (-6.5916, 0.056, None),
    (-24.2309, 0.268, (1.584, 30.13)),
    (-53.6765, 0.061, None),  # 5
    (-3.8925, 0.19, (1.614, 25.58)),
    (8.4023, 0.233, None),
    (33.3437, 0.305, (1.544, 55.57)),
    (-109.6529, 0.118, None),
    (-6.0759, 0.383, (1.544, 55.57)),  # 10
    (-0.8843, 0.176, None),
    (20.4426, 0.416, (1.535, 56.16)),
    (0.8508, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.607, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.08, 3.169e-01, -8.915e-01, 1.671e+00, -2.822e+00, 9.089e-01, -1.764e-01),
    3: (0.0, -2.139e-01, -2.082e-01, -8.754e-01, 3.791e+00, -8.083e+00, 6.222e+00),
    4: (0.0, -1.102e-01, -3.151e-01, 1.503e+00, -8.996e+00, 1.967e+01, -1.542e+01),
    5: (0.0, -1.749e-01, 1.584e-02, 6.096e-01, -4.457e+00, 6.212e+00, -2.875e+00),
    6: (-5.432, -3.263e-01, 1.054e-01, 1.942e+00, -4.73e+00, 3.489e+00, 0.0),
    7: (99.05, -8.822e-02, -2.668e-02, 7.118e-01, -6.995e-01, 2.073e-01, 0.0),
    8: (0.0, -9.617e-02, 1.82e-01, -1.136e+00, 2.584e+00, -2.537e+00, 9.429e-01),
    9: (0.0, -2.67e-01, 5.757e-02, 1.459e-04, 6.57e-02, 0.0, 0.0),
    10: (-56.37, -7.867e-02, -8.189e-03, 2.589e-02, -1.432e-02, 0.0, 0.0),
    11: (-5.227, -1.397e-01, 5.071e-01, -7.648e-01, 6.22e-01, -2.259e-01, 2.236e-02),
    12: (0.0, -2.171e-01, -2.038e-02, 4.946e-02, 3.55e-04, 5.446e-03, -4.458e-03),
    13: (-5.561, -1.896e-01, 1.142e-01, -5.427e-02, 1.609e-02, -2.632e-03, 1.684e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9658435B2/example-1")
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
