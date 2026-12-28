"""US11199684B2/embodiment-3: miniature camera lens, 7 elements, 4.735 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.735 / 1.55
HALF_FIELD = 36.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.372, None),  # 1: stop
    (3.12, 0.348, (2.1541, 50.73)),
    (4.643, 0.067, None),
    (6.036, 0.702, (1.5462, 55.82)),
    (8.382, 0.302, None),  # 5
    (5.684, 0.233, (1.6667, 20.53)),
    (3.285, 0.104, None),
    (21.18, 1.709, (2.1545, 50.73)),
    (5.081, 0.022, None),
    (1.657, 0.802, (1.5462, 55.82)),  # 10
    (3.414, 0.192, None),
    (1.602, 0.561, (1.5462, 55.82)),
    (3.51, 0.86, None),
    (-1.38, 0.288, (1.5462, 55.69)),
    (-1.725, 0.535, None),  # 15
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.075, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.3149, -8.6842e-03, -3.4059e-04, -3.7935e-04, 6.4962e-04, -6.7519e-04, 3.0976e-04, -5.2762e-05),
    3: (2.0369, -1.3337e-02, 1.7793e-02, -1.4427e-02, 7.6736e-03, -1.5633e-03, 7.7999e-05, -1.4503e-05),
    4: (12.329, -8.4489e-03, 2.5957e-02, -2.5898e-02, 1.6876e-02, -4.8182e-03, 5.9399e-04, -4.2687e-05),
    5: (29.178, 6.3887e-03, -3.2371e-02, 6.8486e-02, -9.6548e-02, 7.5422e-02, -3.011e-02, 4.8837e-03),
    6: (12.316, -7.6467e-02, 2.9537e-02, -1.4111e-01, 1.8886e-01, -1.181e-01, 3.5916e-02, -4.2527e-03),
    7: (3.207, -5.4246e-02, 7.746e-02, -1.9455e-01, 1.9015e-01, -1.0037e-01, 2.9318e-02, -3.7158e-03),
    8: (98.198, 1.7053e-04, 7.0371e-02, -1.0336e-01, 6.4484e-02, -1.965e-02, 3.0448e-03, -2.1853e-04),
    9: (-385.9, -1.1279e-01, 9.1704e-02, -5.1558e-02, 1.704e-02, -1.2908e-03, -7.1337e-04, 1.1858e-04),
    10: (-31.387, -1.1732e-01, 1.3471e-02, 4.4492e-02, -4.1147e-02, 1.8917e-02, -4.1919e-03, 2.6884e-04),
    11: (-3.2298, -1.652e-01, 4.5778e-02, 2.6275e-02, -3.0629e-02, 1.366e-02, -2.9493e-03, 2.4847e-04),
    12: (-7.5981, -8.6048e-03, -1.3281e-01, 1.0306e-01, -4.0065e-02, 8.9272e-03, -1.3172e-03, 1.0776e-04),
    13: (-26.443, 3.0175e-02, -1.2122e-01, 7.5778e-02, -2.5117e-02, 4.715e-03, -4.6409e-04, 1.8672e-05),
    14: (-2.7479, -1.2615e-01, 4.3635e-02, -3.7382e-03, -1.8781e-04, 6.5618e-05, -1.0492e-05, 8.1671e-07),
    15: (-0.5882, -1.1127e-02, 3.1521e-02, -8.3125e-03, 1.1015e-03, -9.1699e-05, 5.0955e-06, -1.2603e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11199684B2/embodiment-3")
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
