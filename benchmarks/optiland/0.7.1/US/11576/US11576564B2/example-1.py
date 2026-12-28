"""US11576564B2/example-1: wide-angle lens, 6 elements, 1 mm, f/2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.2569
STOP = 7
EPD = 1 / 2.99
HALF_FIELD = 80.605

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.5814, (1.88815, 40.76)),  # 1
    (1.5512, 1.628, None),
    (-4.3467, 1.7675, (1.93429, 18.9)),
    (-4.3467, 0.9303, None),
    (INF, 0.9303, (1.49557, 75)),  # 5
    (INF, 0.0698, None),
    (INF, 0.4884, None),  # 7: stop
    (8.712, 2.4187, (1.70442, 30.13)),
    (-5.6212, 0.3023, None),
    (8.3027, 1.535, (1.73234, 54.68)),  # 10
    (-2.935, 0.5582, (1.97189, 17.47)),
    (-22.1755, 0.6326, None),
    (3.149, 3.0234, (1.51825, 64.14)),
    (INF, 0.0233, (1.515, 64)),
    (INF, 0.814, (1.507, 63.26)),  # 15
    (INF, 0.003047, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-1")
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
