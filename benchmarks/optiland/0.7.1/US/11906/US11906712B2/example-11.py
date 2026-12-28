"""US11906712B2/example-11: wide-angle lens, 9 elements, 0.415 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 11
EPD = 0.415 / 5
HALF_FIELD = 70.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.4, 0.45, (1.883, 40.7)),  # 1
    (1.092, 1.245, None),
    (-12.942, 0.4, (1.883, 40.7)),
    (2.024, 0.305, None),
    (INF, 0.5, (1.883, 40.7)),  # 5
    (INF, 2.8, (1.883, 40.7)),
    (INF, 0.1, None),
    (2.373, 0.3, (1.883, 40.7)),
    (0.939, 0.567, (1.6989, 30.1)),
    (-3.62, 0.05, None),  # 10
    (INF, 0.05, None),  # 11: stop
    (1.255, 0.4, (1.9229, 18.9)),
    (0.697, 0.595, (1.4387, 94.9)),
    (-1.634, 0.1, None),
    (-14.592, 0.681, (1.883, 40.7)),  # 15
    (-0.719, 0.4, (1.8052, 25.4)),
    (-19.699, 0.102, None),
    (-17.286, 0.544, (1.883, 40.7)),
    (-3.616, 0.3, None),
    (INF, 0.3, (1.5163, 64.1)),  # 20
    (INF, 0.03, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11906712B2/example-11")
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
