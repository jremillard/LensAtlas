"""US8767320B2/table-7: wide-angle lens, 5 elements, 1.37 mm, f/8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 16.3
STOP = 5
EPD = 1.37 / 8.1
HALF_FIELD = 62.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.717, (1.883, 40.8)),  # 1
    (1.174, 0.235, None),
    (3.842, 1.198, (1.84666, 23.8)),
    (INF, 0.0, None),
    (INF, 0.101, None),  # 5: stop
    (-3.119, 1.243, (1.883, 40.8)),
    (-1.344, 0.538, None),
    (INF, 0.448, (1.92286, 18.9)),
    (2.304, 1.512, (1.816, 46.6)),
    (-3.648, 1.432, None),  # 10
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767320B2/table-7")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
