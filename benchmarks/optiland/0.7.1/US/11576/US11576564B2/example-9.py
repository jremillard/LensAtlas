"""US11576564B2/example-9: wide-angle lens, 6 elements, 1 mm, f/2.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.3989
STOP = 7
EPD = 1 / 2.97
HALF_FIELD = 80.5

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.585, (1.88815, 40.76)),  # 1
    (1.6086, 1.9487, None),
    (-5.822, 1.7783, (1.97189, 17.47)),
    (-4.0591, 0.351, None),
    (INF, 0.936, (1.49557, 75)),  # 5
    (INF, 0.0702, None),
    (INF, 0.688, None),  # 7: stop
    (-8.0396, 1.8251, (1.88815, 40.76)),
    (-3.7979, 0.1048, None),
    (5.8883, 1.5675, (1.73234, 54.68)),  # 10
    (-3.8606, 0.702, (1.97189, 17.47)),
    (INF, 0.6375, None),
    (3.1724, 2.9249, (1.51825, 64.14)),
    (INF, 0.0234, (1.515, 64)),
    (INF, 0.819, (1.507, 63.26)),  # 15
    (INF, 0.005735, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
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
