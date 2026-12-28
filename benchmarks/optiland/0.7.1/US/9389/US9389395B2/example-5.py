"""US9389395B2/example-5: miniature camera lens, 4 elements, 2.69 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.69 / 2.31
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.115, None),  # 1: stop
    (1.283, 0.502, (1.5438, 55.57)),
    (-13.026, 0.028, None),
    (12.004, 0.19, (1.6349, 23.97)),
    (2.38, 0.431, None),  # 5
    (-2.341, 0.795, (1.5348, 55.66)),
    (-0.646, 0.016, None),
    (2.628, 0.374, (1.5348, 55.66)),
    (0.565, 0.26, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.671, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.508e-02, 1.467e-01, -1.712e+00, 4.703e+00, -6.693e+00, 0.0, 0.0),
    3: (0.0, 4.801e-01, -6.082e+00, 1.918e+01, -3.018e+01, 1.84e+01, 0.0, 0.0),
    4: (0.0, 7.203e-01, -6.676e+00, 2.016e+01, -3.003e+01, 1.924e+01, 0.0, 0.0),
    5: (0.0, 4.629e-01, -1.764e+00, 3.438e+00, 8.854e-01, -1.273e+01, 1.809e+01, -7.426e+00),
    6: (0.0, 1.164e-01, -2.306e-01, -6.057e-01, 2.361e+00, -2.363e+00, 5.751e-01, 0.0),
    7: (-3.811, -1.9e-01, -4.011e-01, 1.934e+00, -3.932e+00, 4.239e+00, -2.185e+00, 4.204e-01),
    8: (0.0, -6.137e-01, 5.734e-01, -4.925e-01, 3.628e-01, -1.642e-01, 3.873e-02, -3.681e-03),
    9: (-4.92, -2.815e-01, 2.572e-01, -1.816e-01, 8.481e-02, -2.473e-02, 4.022e-03, -2.741e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389395B2/example-5")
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
