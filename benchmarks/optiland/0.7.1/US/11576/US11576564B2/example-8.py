"""US11576564B2/example-8: wide-angle lens, 6 elements, 1 mm, f/3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.3213
STOP = 7
EPD = 1 / 3.01
HALF_FIELD = 80.5

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.583, (1.88815, 40.76)),  # 1
    (1.5932, 1.9867, None),
    (-5.9937, 1.7724, (1.97189, 17.47)),
    (-4.1272, 0.3498, None),
    (INF, 0.9329, (1.49557, 75)),  # 5
    (INF, 0.07, None),
    (INF, 0.7976, None),  # 7: stop
    (-8.0226, 1.8191, (1.88815, 40.76)),
    (-3.8074, 0.0875, None),
    (5.7073, 1.6161, (1.79196, 47.37)),  # 10
    (-4.0226, 0.6996, (1.97189, 17.47)),
    (21.4755, 0.6237, None),
    (3.0931, 2.9152, (1.51825, 64.14)),
    (INF, 0.0233, (1.515, 64)),
    (INF, 0.8162, (1.507, 63.26)),  # 15
    (INF, 0.005149, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-8")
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
