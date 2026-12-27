"""US10191253B2/example-1: camera lens, 12 elements, 17.27 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 17.27 / 1.28
HALF_FIELD = 36.455

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.39, 1.5, (1.58313, 59.38)),  # 1
    (18.061, 3.03, None),
    (37.369, 5.62, (2.00069, 25.46)),
    (-34.405, 1.0, (1.8061, 40.92)),
    (21.776, 6.79, None),  # 5
    (-13.943, 1.2, (1.80518, 25.42)),
    (104.914, 5.5, (1.72916, 54.68)),
    (-23.818, 0.4, None),
    (-51.466, 3.06, (2.001, 29.13)),
    (-27.493, 0.4, None),  # 10
    (456.546, 3.21, (1.72916, 54.68)),
    (-54.882, 0.6, None),
    (INF, 0.6, None),  # 13: stop
    (31.746, 6.64, (1.43875, 94.93)),
    (-57.403, 2.6, None),  # 15
    (55.821, 1.2, (1.88202, 37.22)),
    (21.4, 8.9, None),
    (58.597, 7.89, (1.497, 81.61)),
    (-22.104, 0.4, None),
    (53.129, 6.95, (1.6516, 58.55)),  # 20
    (-157.363, 0.4, None),
    (46.04, 1.5, (1.84666, 23.78)),
    (25.0, 13.44, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.39089e-05, -3.51071e-08, 3.62113e-11, 0.0),
    5: (2.001, 9.68258e-06, -1.18998e-08, -7.2454e-10, 0.0),
    16: (0.0, -2.43484e-05, 3.04464e-08, -1.53837e-11, 0.0),
    17: (0.0, -1.81003e-05, 8.2351e-09, -2.70354e-11, 2.00162e-14),
    19: (0.0, 1.70588e-05, -1.01511e-08, 4.76074e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-1")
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
