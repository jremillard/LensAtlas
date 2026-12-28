"""US9804364B2/example-7: miniature camera lens, 6 elements, 3.057 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.057 / 2.21
HALF_FIELD = 43.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.778, 0.419, (1.5438, 55.57)),  # 1
    (-3.966, 0.063, None),
    (INF, -0.021, None),  # 3: stop
    (4.66, 0.53, (1.5438, 55.57)),
    (-2.607, 0.02, None),  # 5
    (2.678, 0.28, (1.6349, 23.97)),
    (1.305, 0.376, None),
    (3.858, 0.33, (1.6349, 23.97)),
    (2.969, 0.204, None),
    (-3.95, 0.81, (1.5346, 56.16)),  # 10
    (-0.829, 0.04, None),
    (3.17, 0.544, (1.5346, 56.16)),
    (0.8, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.442, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -6.049e-02, 4.012e-02, -7.967e-03, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.188e-02, -5.692e-02, 8.272e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 7.33e-02, -1.868e-01, 1.472e-01, -8.557e-02, 0.0, 0.0, 0.0),
    5: (5.347, 4.688e-02, -2.166e-01, 2.501e-01, -7.62e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.27e-01, -1.469e-02, -8.568e-02, 2.791e-01, -1.411e-01, 0.0, 0.0),
    7: (-3.2, -4.689e-02, 1.525e-01, -2.825e-01, 2.719e-01, -9.551e-02, 0.0, 0.0),
    8: (0.0, -1.515e-01, 3.233e-02, 1.235e-01, -1.066e-01, 2.51e-02, 0.0, 0.0),
    9: (0.0, -1.171e-01, 2.544e-02, 1.067e-02, -5.353e-03, -2.398e-04, 0.0, 0.0),
    10: (0.0, 8.962e-02, 7.062e-04, -4.232e-02, 2.859e-02, -5.762e-03, 0.0, 0.0),
    11: (-3.588, -1.249e-01, 1.184e-01, -7.326e-02, 4.326e-02, -9.553e-03, -7.067e-04, 3.237e-04),
    12: (0.0, -1.304e-01, 2.693e-02, -1.936e-03, 1.247e-04, -6.613e-05, 1.617e-05, -1.479e-06),
    13: (-4.866, -7.24e-02, 2.626e-02, -8.132e-03, 1.645e-03, -1.892e-04, 9.21e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-7")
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
