"""US8427763B2/table-1: camera lens, 9 elements, 32 mm, f/1.2. Optiland 0.7.1.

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
    (28.9228, 4.3, (1.5924, 68.36)),  # 1
    (228.3618, 0.1, None),
    (26.0101, 3.39, (1.5924, 68.36)),
    (63.1641, 0.1, None),
    (19.3125, 4.33, (1.816, 46.62)),  # 5
    (20.7366, 1.7, None),
    (60.3267, 1.3, (1.6727, 32.1)),
    (10.9478, 4.14, None),
    (INF, 4.55, None),  # 9: stop
    (-12.1627, 1.0, (1.6727, 32.1)),  # 10
    (69.4239, 5.19, (1.883, 40.76)),
    (-20.9084, 0.1, None),
    (270.4986, 2.85, (1.755, 52.32)),
    (-37.4965, 0.1, None),
    (46.6626, 4.5, (1.883, 40.76)),  # 15
    (-25.936, 2.99, (1.7618, 26.52)),
    (258.698, 7.98, None),
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),  # 20
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-1")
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
