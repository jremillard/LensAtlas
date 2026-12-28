"""US11576564B2/example-2: wide-angle lens, 6 elements, 1 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.3425
STOP = 7
EPD = 1 / 3.05
HALF_FIELD = 80.276

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.5836, (1.88815, 40.76)),  # 1
    (1.699, 1.1513, None),
    (-3.99, 1.8086, (1.93429, 18.9)),
    (-4.6051, 1.2726, None),
    (INF, 0.9337, (1.49557, 75)),  # 5
    (INF, 1.2726, None),
    (INF, 0.07, None),  # 7: stop
    (INF, 0.0, None),
    (9.1795, 1.9518, (1.80642, 34.97)),
    (-7.3019, 0.9682, None),  # 10
    (7.059, 1.6605, (1.73234, 54.68)),
    (-3.1987, 0.7417, (1.97189, 17.47)),
    (-23.4257, 0.6491, None),
    (2.9461, 2.5677, (1.51825, 64.14)),
    (INF, 0.0233, (1.515, 64)),  # 15
    (INF, 0.817, (1.507, 63.26)),
    (INF, 0.013442, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-2")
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
