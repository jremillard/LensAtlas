"""US8773771B2/example-5: miniature camera lens, 4 elements, 3 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3 / 2.2
HALF_FIELD = 37.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (2.227, 0.79, (1.53368, 55.9)),
    (-1.464, 0.05, None),
    (-3.35, 0.39, (1.58366, 30.31)),
    (2.053, 0.44, None),  # 5
    (-3.779, 0.72, (1.53368, 55.9)),
    (-0.622, 0.11, None),
    (-7.507, 0.4, (1.53368, 55.9)),
    (0.799, 0.68, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.55, -8.06882e-02, -4.02224e-02, -2.30828e-01, 9.62003e-02, -4.85076e-02, 0.0, 0.0),
    3: (-10.955, -3.60275e-01, 3.52684e-01, -2.21528e-01, -1.82257e-02, 3.73561e-02, 0.0, 0.0),
    4: (-59.899, -2.57936e-01, 1.58385e-01, 2.43965e-01, -6.49317e-02, -6.77801e-02, 0.0, 0.0),
    5: (-12.113, 5.50624e-02, -7.39045e-02, 4.29937e-02, 3.64779e-02, -7.44165e-03, 0.0, 0.0),
    6: (-3.322, -1.334e-01, 3.47297e-01, -2.79014e-01, 7.23383e-02, 4.71426e-03, 3.67525e-03, -5.69845e-03),
    7: (-3.229, -2.91677e-01, 3.37029e-01, -1.06206e-01, 1.36341e-02, 8.08565e-04, 1.30084e-04, 2.18372e-04),
    9: (-7.06, -8.10147e-02, 2.17944e-02, -4.95708e-03, 4.16311e-04, -4.94297e-06, -9.4088e-07, -1.31054e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8773771B2/example-5")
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
