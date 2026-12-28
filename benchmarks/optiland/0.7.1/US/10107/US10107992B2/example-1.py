"""US10107992B2/example-1: telephoto lens, 17 elements, 293.94 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 293.94 / 4.08
HALF_FIELD = 2.115

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.391, 10.5, (1.48749, 70.23)),  # 1
    (280.921, 45.6, None),
    (82.52, 2.96, (1.741, 52.64)),
    (47.128, 9.79, (1.437, 95.1)),
    (346.425, 1.3, None),  # 5
    (74.653, 9.45, (1.437, 95.1)),
    (-119.184, 2.38, (1.8061, 40.92)),
    (164.514, 28.52, None),
    (77.016, 1.9, (1.7725, 49.6)),
    (41.957, 7.34, (1.54814, 45.79)),  # 10
    (-263.942, 3.95, None),
    (INF, 20.3, None),  # 12: stop
    (164.735, 1.88, (1.8081, 22.76)),
    (-172.861, 0.97, (1.713, 53.87)),
    (26.686, 24.21, None),  # 15
    (30.684, 3.61, (1.497, 81.61)),
    (529.265, 3.3, None),
    (182.862, 3.25, (1.8081, 22.76)),
    (-38.287, 0.9, (1.60311, 60.64)),
    (20.648, 5.08, None),  # 20
    (-26.287, 0.9, (1.713, 53.87)),
    (124.505, 2.28, None),
    (60.842, 8.12, (1.58313, 59.38)),
    (-24.754, 1.8, (1.92286, 20.88)),
    (-40.288, 0.29, None),  # 25
    (112.212, 9.46, (1.72047, 34.71)),
    (-22.904, 1.8, (1.92286, 20.88)),
    (-44.272, 31.75, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10107992B2/example-1")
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
