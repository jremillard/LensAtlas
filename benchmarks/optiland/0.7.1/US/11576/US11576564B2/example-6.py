"""US11576564B2/example-6: wide-angle lens, 6 elements, 1 mm, f/3.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 22.9341
STOP = 5
EPD = 1 / 3.04
HALF_FIELD = 80.497

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.5734, (1.88815, 40.76)),  # 1
    (1.5297, 2.4139, None),
    (-4.3408, 1.8806, (1.97189, 17.47)),
    (-5.0674, 0.344, None),
    (INF, 0.0688, None),  # 5: stop
    (INF, 0.0, None),
    (10.0719, 2.0182, (1.70442, 30.13)),
    (-5.3424, 0.2225, None),
    (INF, 0.9174, (1.49557, 75)),
    (INF, 0.2293, None),  # 10
    (8.1047, 1.5753, (1.77621, 49.6)),
    (-2.5801, 0.688, (1.97189, 17.47)),
    (-18.6603, 0.6026, None),
    (3.0319, 2.9814, (1.51825, 64.14)),
    (INF, 0.0229, (1.515, 64)),  # 15
    (INF, 0.8027, (1.507, 63.26)),
    (INF, 0.003449, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-6")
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
