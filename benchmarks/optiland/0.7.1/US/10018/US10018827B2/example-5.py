"""US10018827B2/example-5: wide-angle lens, 5 elements, 1.038 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 26.7261
STOP = 6
EPD = 1.038 / 4
HALF_FIELD = 65.9

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.4537, (1.88815, 40.76)),  # 1
    (1.3405, 0.9553, None),
    (-8.9042, 0.9083, (1.93429, 18.9)),
    (-6.2408, 0.6337, None),
    (INF, 0.8909, (1.515, 75)),  # 5
    (INF, 0.0668, None),  # 6: stop
    (INF, 0.2178, None),
    (8.3852, 1.5546, (1.88815, 40.76)),
    (-3.1907, 0.2108, None),
    (4.2329, 1.5549, (1.69979, 55.53)),  # 10
    (-1.6823, 0.5571, (1.93429, 18.9)),
    (-10.8415, 0.5477, None),
    (INF, 1.0022, (1.51825, 64.14)),
    (INF, 0.0223, (1.515, 64)),
    (INF, 0.7795, (1.507, 63.26)),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US10018827B2/example-5")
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
