"""US10107992B2/example-2: telephoto lens, 18 elements, 294.1 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 294.1 / 4.08
HALF_FIELD = 2.115

ROWS = [  # radius, thickness, (index, Abbe number)
    (152.697, 7.35, (1.48749, 70.23)),  # 1
    (635.66, 17.0, None),
    (65.873, 9.98, (1.497, 81.61)),
    (168.604, 22.65, None),
    (83.128, 3.0, (1.834, 37.16)),  # 5
    (39.401, 9.99, (1.497, 81.61)),
    (247.375, 0.2, None),
    (47.092, 9.09, (1.437, 95.1)),
    (-375.772, 2.5, (1.7725, 49.6)),
    (52.273, 16.34, None),  # 10
    (103.357, 4.29, (1.80518, 25.46)),
    (1037.201, 4.13, None),
    (INF, 20.0, None),  # 13: stop
    (5156.932, 2.54, (1.85478, 24.8)),
    (-52.053, 0.9, (1.713, 53.87)),  # 15
    (28.7, 19.84, None),
    (30.889, 6.8, (1.497, 81.61)),
    (-37.936, 1.5, (1.85478, 24.8)),
    (-60.988, 3.1, None),
    (-230.987, 3.79, (1.85478, 24.8)),  # 20
    (-27.89, 1.0, (1.6968, 55.53)),
    (34.148, 3.37, None),
    (-44.563, 1.0, (1.58313, 59.38)),
    (32.47, 3.42, None),
    (43.045, 9.01, (1.64769, 33.79)),  # 25
    (-22.0, 1.6, (1.92286, 20.88)),
    (-88.862, 1.5, None),
    (72.0, 8.75, (1.5927, 35.31)),
    (-26.858, 1.7, (1.92286, 20.88)),
    (-40.716, 29.05, None),  # 30
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107992B2/example-2")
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
