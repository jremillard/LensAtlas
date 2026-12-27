"""US10768396B2/example-17: wide-angle lens, 16 elements, 6.106 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 6.106 / 2.88
HALF_FIELD = 61.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.821, 1.75, (1.816, 46.62)),  # 1
    (23.0, 10.201, None),
    (24.848, 2.0, (1.497, 81.54)),
    (8.532, 9.584, None),
    (113.233, 1.4, (1.497, 81.54)),  # 5
    (26.615, 6.852, None),
    (-54.245, 1.15, (1.91082, 35.25)),
    (49.559, 2.58, None),
    (46.316, 3.072, (2.00069, 25.46)),
    (-164.939, 22.329, None),  # 10
    (23.814, 0.5, (1.92286, 18.9)),
    (11.718, 3.136, (1.78472, 25.68)),
    (-534.088, 1.9, None),
    (INF, 1.75, None),  # 14: stop
    (29.472, 1.851, (1.43875, 94.93)),  # 15
    (-50.433, 3.858, None),
    (116.067, 2.5, (1.497, 81.54)),
    (-13.561, 0.344, None),
    (-12.586, 0.5, (1.83481, 42.71)),
    (31.332, 3.206, None),  # 20
    (42.65, 1.098, (1.84666, 23.78)),
    (34.31, 0.1, None),
    (13.565, 0.65, (1.74, 28.3)),
    (9.557, 3.598, (1.43875, 94.93)),
    (-182.982, 0.1, None),  # 25
    (24.499, 2.893, (1.80518, 25.42)),
    (-20.831, 0.623, None),
    (-26.28, 0.5, (1.85026, 32.27)),
    (10.5, 3.934, (1.55332, 71.68)),
    (-25.08, 14.614, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.1667e-06, -2.0226e-07, 6.5181e-10, -6.76e-13, 0.0),
    4: (-0.7827, 3.4137e-06, 1.1615e-07, -1.0435e-08, 4.6445e-11, -6.5411e-14),
    6: (-27.7162, 2.2285e-04, -2.5634e-06, 4.3176e-08, -3.2839e-10, 1.2321e-12),
    30: (6.345, 1.4825e-04, 2.8156e-07, 1.237e-08, -3.2638e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10768396B2/example-17")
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
