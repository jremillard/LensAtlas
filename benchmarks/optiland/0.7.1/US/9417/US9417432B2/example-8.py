"""US9417432B2/example-8: miniature camera lens, 5 elements, 4.564 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.564 / 2.04
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.974, 0.678, (1.5438, 55.57)),
    (-18.69, 0.047, None),
    (4.428, 0.2, (1.6349, 23.97)),
    (1.859, 0.517, None),  # 5
    (-100.0, 0.928, (1.5346, 56.16)),
    (-7.929, 0.502, None),
    (100.0, 0.472, (1.5348, 55.66)),
    (-2.627, 0.64, None),
    (-19.347, 0.5, (1.5348, 55.66)),  # 10
    (1.831, 0.32, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.276e-02, -1.594e-02, 2.426e-02, -1.102e-02, 1.995e-03, 0.0, 0.0),
    3: (0.0, 4.46e-02, -1.045e-02, 1.024e-02, -1.506e-02, 3.036e-03, 0.0, 0.0),
    4: (0.0, -7.848e-02, 1.105e-01, -7.858e-02, 2.344e-03, 5.327e-03, 0.0, 0.0),
    5: (0.0, -1.204e-01, 1.439e-01, -9.147e-02, 1.578e-02, 5.31e-03, 0.0, 0.0),
    6: (0.0, -4.331e-02, 2.981e-02, -2.204e-02, 1.6e-02, -3.175e-03, 0.0, 0.0),
    7: (0.0, -2.657e-02, -4.301e-02, 3.807e-02, -1.549e-02, 2.902e-03, 0.0, 0.0),
    8: (0.0, 6.45e-02, -7.237e-02, 2.54e-02, -5.678e-03, 5.955e-04, 0.0, 0.0),
    9: (-5.889, 8.477e-02, -5.589e-02, 1.184e-02, 1.365e-04, -3.111e-04, 2.591e-05, 0.0),
    10: (0.0, -8.449e-02, -2.308e-04, 1.087e-02, -3.076e-03, 3.908e-04, -2.455e-05, 6.199e-07),
    11: (-5.988, -6.577e-02, 1.938e-02, -4.166e-03, 6.213e-04, -6.324e-05, 3.857e-06, -1.014e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417432B2/example-8")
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
