"""US11576564B2/example-4: wide-angle lens, 6 elements, 1 mm, f/3.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.2124
STOP = 7
EPD = 1 / 3.04
HALF_FIELD = 80.5

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.5803, (1.88815, 40.76)),  # 1
    (1.5483, 1.7183, None),
    (-4.418, 1.7274, (1.97189, 17.47)),
    (-5.2414, 0.4642, None),
    (INF, 0.9285, (1.49557, 75)),  # 5
    (INF, 0.0696, None),
    (INF, 0.4178, None),  # 7: stop
    (9.5965, 2.1113, (1.76167, 27.51)),
    (-5.1377, 0.6151, None),
    (8.8656, 1.5088, (1.77621, 49.6)),  # 10
    (-2.4939, 0.6964, (1.97189, 17.47)),
    (-21.844, 0.6107, None),
    (3.143, 3.0176, (1.51825, 64.14)),
    (INF, 0.0232, (1.515, 64)),
    (INF, 0.8124, (1.507, 63.26)),  # 15
    (INF, 0.002978, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-4")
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
