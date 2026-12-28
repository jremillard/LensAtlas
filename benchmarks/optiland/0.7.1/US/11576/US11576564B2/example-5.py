"""US11576564B2/example-5: wide-angle lens, 6 elements, 1 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.0995
STOP = 7
EPD = 1 / 3.05
HALF_FIELD = 80.497

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.5775, (1.88815, 40.76)),  # 1
    (1.5407, 1.9851, None),
    (-4.6318, 1.7556, (1.97189, 17.47)),
    (-4.913, 0.3465, None),
    (INF, 0.924, (1.49557, 75)),  # 5
    (INF, 0.0693, None),
    (INF, 0.462, None),  # 7: stop
    (9.7958, 1.9866, (1.70442, 30.13)),
    (-5.2719, 0.6484, None),
    (7.8333, 1.5246, (1.75844, 52.32)),  # 10
    (-2.7875, 0.693, (1.97189, 17.47)),
    (-26.3095, 0.6087, None),
    (3.1277, 3.0029, (1.51825, 64.14)),
    (INF, 0.0231, (1.515, 64)),
    (INF, 0.8085, (1.507, 63.26)),  # 15
    (INF, 0.002572, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-5")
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
