"""US11576564B2/example-3: wide-angle lens, 6 elements, 1 mm, f/3.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 22.0481
STOP = 7
EPD = 1 / 3.02
HALF_FIELD = 80.499

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.5802, (1.88815, 40.76)),  # 1
    (1.5271, 1.9077, None),
    (-5.7613, 1.2765, (1.93429, 18.9)),
    (-4.9162, 0.4642, None),
    (INF, 0.9283, (1.49557, 75)),  # 5
    (INF, 0.0696, None),
    (INF, 0.5477, None),  # 7: stop
    (10.5798, 2.3209, (1.81264, 25.42)),
    (-5.6891, 0.3017, None),
    (9.075, 1.6695, (1.88815, 40.76)),  # 10
    (-2.4174, 0.6963, (1.97189, 17.47)),
    (INF, 0.4766, None),
    (3.1332, 2.785, (1.51825, 64.14)),
    (INF, 0.0232, (1.515, 64)),
    (INF, 0.8123, (1.507, 63.26)),  # 15
    (INF, 0.004969, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-3")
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
