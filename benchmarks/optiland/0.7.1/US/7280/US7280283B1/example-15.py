"""US7280283B1/example-15: camera lens, 6 elements, 1 mm, f/9.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 13.7201
STOP = 7
EPD = 1 / 9.28
HALF_FIELD = 33.9725

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2744, (1.7682, 71.79)),  # 1
    (INF, 0.196, None),
    (1.99, 0.196, (1.883, 40.76)),
    (0.6323, 0.1646, None),
    (INF, 0.0118, None),  # 5
    (INF, 2.156, (1.883, 40.76)),
    (INF, 0.0118, None),  # 7: stop
    (INF, 0.2413, (1.72916, 54.68)),
    (-1.1327, 0.2744, None),
    (1.3801, 0.5096, (1.883, 40.76)),  # 10
    (-2.7705, 0.2352, (1.74077, 27.79)),
    (0.7895, 0.1764, None),
    (INF, 0.2352, (1.518, 74.6)),
    (INF, 0.0392, None),
    (3.2999, 0.196, (1.92286, 18.9)),  # 15
    (1.5997, 0.588, (1.51633, 64.14)),
    (-1.7023, 0.1764, None),
    (INF, 0.3959, (1.51633, 64.14)),
    (INF, 0.392, (1.6135, 50.2)),
    (INF, 0.0021, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US7280283B1/example-15")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
