"""US7280283B1/example-6: camera lens, 6 elements, 1 mm, f/8.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 20.8169
STOP = 9
EPD = 1 / 8.88
HALF_FIELD = 36.3575

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2914, (1.7682, 71.79)),  # 1
    (INF, 0.2082, None),
    (2.767, 0.2082, (1.883, 40.76)),
    (0.7149, 0.1874, None),
    (INF, 0.6245, (1.883, 40.76)),  # 5
    (INF, 0.4413, (1.883, 40.76)),
    (INF, 0.7619, (1.883, 40.76)),
    (INF, 0.458, (1.883, 40.76)),
    (INF, 0.0125, None),  # 9: stop
    (INF, 0.3664, (1.788, 47.37)),  # 10
    (-1.3094, 0.2914, None),
    (1.4751, 0.5412, (1.883, 40.76)),
    (-2.5867, 0.2498, (1.74077, 27.79)),
    (0.8277, 0.1874, None),
    (INF, 0.2498, (1.518, 74.6)),  # 15
    (INF, 0.0416, None),
    (3.2145, 0.2082, (1.84666, 23.78)),
    (1.2411, 0.6245, (1.51633, 64.14)),
    (-1.4459, 0.1874, None),
    (INF, 0.4205, (1.51633, 64.14)),  # 20
    (INF, 0.4163, (1.6135, 50.2)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US7280283B1/example-6")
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
