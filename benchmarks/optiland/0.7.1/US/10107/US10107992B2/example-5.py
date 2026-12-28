"""US10107992B2/example-5: telephoto lens, 18 elements, 294 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 294 / 4.08
HALF_FIELD = 2.105

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.0, 6.3, (1.48749, 70.23)),  # 1
    (185.738, 30.22, None),
    (65.495, 8.86, (1.497, 81.61)),
    (182.775, 31.49, None),
    (102.065, 3.0, (1.834, 37.16)),  # 5
    (35.358, 9.46, (1.497, 81.61)),
    (353.069, 3.03, None),
    (50.366, 8.26, (1.437, 95.1)),
    (-127.828, 2.6, (1.7725, 49.6)),
    (68.292, 3.78, None),  # 10
    (60.689, 4.19, (1.80518, 25.46)),
    (184.94, 3.74, None),
    (INF, 21.85, None),  # 13: stop
    (3189.272, 1.86, (1.84666, 23.78)),
    (-102.991, 1.0, (1.7725, 49.6)),  # 15
    (33.769, 22.0, None),
    (36.244, 1.5, (1.84666, 23.78)),
    (25.239, 5.84, (1.497, 81.61)),
    (-65.798, 3.29, None),
    (-231.178, 3.35, (1.80518, 25.46)),  # 20
    (-26.952, 1.0, (1.6968, 55.53)),
    (25.434, 3.38, None),
    (-44.292, 1.0, (1.58313, 59.38)),
    (58.276, 3.3, None),
    (47.386, 6.21, (1.64769, 33.79)),  # 25
    (-44.237, 1.5, (1.92286, 18.9)),
    (-72.107, 1.11, None),
    (55.076, 9.0, (1.69895, 30.13)),
    (-30.98, 1.5, (1.92286, 18.9)),
    (-100.926, 29.84, None),  # 30
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107992B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
