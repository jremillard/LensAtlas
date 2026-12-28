"""US7280283B1/example-14: camera lens, 6 elements, 1 mm, f/9.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.0174
STOP = 7
EPD = 1 / 9.07
HALF_FIELD = 34.1525

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2803, (1.7682, 71.79)),  # 1
    (INF, 0.2002, None),
    (2.3752, 0.2002, (1.883, 40.76)),
    (0.6814, 0.1682, None),
    (INF, 0.012, None),  # 5
    (INF, 2.2027, (1.883, 40.76)),
    (INF, 0.012, None),  # 7: stop
    (INF, 0.2465, (1.72916, 54.68)),
    (-1.1787, 0.2803, None),
    (1.3151, 0.5206, (1.883, 40.76)),  # 10
    (-1.9499, 0.2403, (1.74077, 27.79)),
    (0.723, 0.1802, None),
    (INF, 0.2403, (1.518, 74.6)),
    (INF, 0.04, None),
    (3.0872, 0.2002, (1.92286, 18.9)),  # 15
    (1.0404, 0.6007, (1.51633, 64.14)),
    (-1.0701, 0.1802, None),
    (INF, 0.4045, (1.51633, 64.14)),
    (INF, 0.4005, (1.6135, 50.2)),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US7280283B1/example-14")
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
