"""US10698183B2/table-36: wide-angle lens, 7 elements, 4.935 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.935 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.4, 1.36, (1.77377, 47.2)),  # 1
    (3.662, 3.32, None),
    (INF, 0.66, None),  # 3: stop
    (-7.18, 0.82, (1.51742, 52.2)),
    (32.3, 6.51, (2.001, 29.1)),  # 5
    (-14.15, -0.43, None),
    (INF, 0.63, None),
    (10.35, 5.0, (1.4971, 81.6)),
    (-11.02, 0.79, None),
    (42.8, 0.8, (1.94595, 18)),  # 10
    (9.3, 4.56, (1.55032, 75.5)),
    (-14.27, 2.25, None),
    (17.37, 2.93, (1.83441, 37.3)),
    (25.21, 3.353, None),
    (INF, 0.4, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.0, -2.2569e-03, 1.0703e-04, -3.0437e-06, 5.474e-08, -4.7288e-10),
    2: (-1.0, -3.1064e-03, 2.4371e-04, -8.5584e-06, 2.8519e-07, 5.7141e-09),
    8: (0.0, -2.1874e-04, 3.6765e-06, -9.604e-08, 3.249e-09, -1.4551e-11),
    9: (0.0, 4.3019e-04, -8.4337e-07, 8.6037e-08, -2.6323e-09, 8.5694e-11),
    13: (0.0, 7.2584e-05, -7.2405e-06, 6.2897e-08, -6.0759e-09, 1.7485e-10),
    14: (0.0, -1.4975e-04, -1.0876e-05, -1.9659e-07, 6.2407e-09, 1.1804e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-36")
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
