"""US9841586B2/example-4: camera lens, 8 elements, 25.878 mm, f/1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 25.878 / 1.76
HALF_FIELD = 23.6324

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.8785, 4.3, (2.00069, 25.5)),  # 1
    (127.8616, 1.5265, None),
    (183.8699, 0.7, (1.51742, 52.1)),
    (10.0557, 7.3268, None),
    (-14.1493, 2.77, (1.75211, 25)),  # 5
    (22.4277, 5.15, (1.72916, 54.7)),
    (-18.52, 0.6, None),
    (INF, 1.7, None),  # 8: stop
    (36.688, 5.5, (1.8042, 46.5)),
    (-51.7984, 2.35, None),  # 10
    (253.2104, 2.5, (1.5338, 55.6)),
    (22.1105, 9.5295, None),
    (31.3591, 6.5, (1.5338, 55.6)),
    (-20.3491, 3.5472, None),
    (-30.6242, 1.0, (1.58144, 40.9)),  # 15
    (-82.3348, 10.8, None),
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    11: (0.0, 1.61276e-05, -5.81668e-07, -2.09502e-09, 7.71341e-10, -2.108e-11, 2.38633e-13, -1.00673e-15),
    12: (0.0, 1.81047e-05, 1.27838e-06, -1.03829e-07, 3.56865e-09, -6.09424e-11, 5.06181e-13, -1.58084e-15),
    13: (0.0, 1.78062e-05, 2.01697e-07, -9.59188e-09, 2.58013e-10, -3.40082e-12, 2.22992e-14, -5.27487e-17),
    14: (0.0, 4.8716e-05, -1.55628e-07, 3.63235e-09, -5.25127e-11, 9.47811e-13, -9.91324e-15, 4.47375e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9841586B2/example-4")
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
