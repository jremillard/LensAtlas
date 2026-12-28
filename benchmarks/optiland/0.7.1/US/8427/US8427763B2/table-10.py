"""US8427763B2/table-10: camera lens, 9 elements, 32 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 32 / 1.2
HALF_FIELD = 14.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.1295, 3.37, (1.5924, 68.36)),  # 1
    (1436.3282, 0.1, None),
    (31.5479, 3.39, (1.5924, 68.36)),
    (112.1635, 0.1, None),
    (21.2165, 5.13, (1.816, 46.62)),  # 5
    (22.6838, 2.49, None),
    (91.6166, 0.8, (1.6477, 33.79)),
    (13.65, 3.88, None),
    (INF, 4.43, None),  # 9: stop
    (-13.6776, 0.8, (1.6989, 30.13)),  # 10
    (309.5468, 6.84, (1.883, 40.76)),
    (-21.5615, 0.1, None),
    (184.5845, 2.86, (1.755, 52.32)),
    (-44.1935, 0.1, None),
    (38.4025, 5.26, (1.883, 40.76)),  # 15
    (-33.3169, 4.61, (1.7618, 26.52)),
    (68.0862, 8.47, None),
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),  # 20
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-10")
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
