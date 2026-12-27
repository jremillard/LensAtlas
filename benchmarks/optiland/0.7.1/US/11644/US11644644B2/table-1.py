"""US11644644B2/table-1: miniature camera lens, 3 elements, 1.939 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.939 / 2.45
HALF_FIELD = 41.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.424, None),  # 1: stop
    (2.308, 0.405, (1.5444, 55.82)),
    (-4.566, 0.62, None),
    (-1.048, 0.503, (1.5444, 55.82)),
    (-0.536, 0.1, None),  # 5
    (0.899, 0.239, (1.64, 23.54)),
    (0.465, 0.624, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.182, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.2587, -7.8215e-01, 1.9663e+01, -3.3843e+02, 3.2862e+03, -1.928e+04, 6.9534e+04, -1.505e+05, 1.7901e+05, -8.9776e+04),
    3: (70.634, -8.5688e-01, 2.6916e+01, -5.8488e+02, 8.0273e+03, -7.1243e+04, 4.1081e+05, -1.4869e+06, 3.0578e+06, -2.709e+06),
    4: (-2.4859, -4.0915e-01, 1.9288e+00, -6.2157e+01, 5.6035e+02, -2.9282e+03, 9.4371e+03, -1.7644e+04, 1.7571e+04, -7.4441e+03),
    5: (-2.2686, 8.996e-02, -1.0761e+01, 1.0489e+02, -6.5753e+02, 2.6224e+03, -6.5884e+03, 1.0022e+04, -8.3281e+03, 2.8777e+03),
    6: (-2.3923, -1.068e+00, 1.3857e+00, -1.0792e+00, 7.4759e-01, -7.6779e-01, 7.7212e-01, -4.7724e-01, 1.5399e-01, -2.0039e-02),
    7: (-3.2972, -6.6758e-01, 1.0667e+00, -1.3526e+00, 1.344e+00, -1.0078e+00, 5.3199e-01, -1.8148e-01, 3.5288e-02, -2.9379e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644644B2/table-1")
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
