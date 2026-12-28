"""US8704937B2/example-3: miniature camera lens, 4 elements, 2.941 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.941 / 2
HALF_FIELD = 39.052

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.055, None),  # 1: stop
    (3.172, 0.795, (1.5447, 56.15)),
    (-2.244, 0.222, None),
    (-2.556, 0.23, (1.63469, 23.87)),
    (-89.331, 0.493, None),  # 5
    (-1.814, 0.656, (1.5447, 56.15)),
    (-1.006, 0.05, None),
    (1.284, 0.582, (1.5447, 56.15)),
    (0.752, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (6.5752, -8.7112e-02, -1.4833e-01, 1.627e-01, -2.702e-01, 0.0, 0.0),
    3: (3.3148, -1.4703e-01, 5.602e-02, 5.9613e-02, -7.1547e-02, 0.0, 0.0),
    4: (-31.503, -5.281e-01, 6.9543e-01, -2.4006e-01, -1.6901e-01, 1.1403e-01, 0.0),
    5: (-48.877, -1.4082e-01, 1.9486e-01, 2.1007e-02, -1.4125e-01, 4.9751e-02, 0.0),
    6: (-19.352, -9.4102e-02, 1.2406e-01, -2.8863e-01, 2.9268e-01, -1.0157e-01, 0.0),
    7: (-4.1515, -2.1687e-01, 2.8104e-01, -3.187e-01, 1.8798e-01, -3.9362e-02, 0.0),
    8: (-4.86, -6.3578e-02, -3.0697e-02, 4.7119e-02, -2.8292e-02, 8.8185e-03, -1.176e-03),
    9: (-3.322, -9.8387e-02, 5.3402e-02, -2.5612e-02, 7.7164e-03, -1.2631e-03, 8.1683e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-3")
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
