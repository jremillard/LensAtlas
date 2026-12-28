"""US8767320B2/table-5: wide-angle lens, 5 elements, 1.195 mm, f/8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 8.39
STOP = 5
EPD = 1.195 / 8.5
HALF_FIELD = 64.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.623, (1.883, 40.8)),  # 1
    (0.877, 0.195, None),
    (2.735, 0.974, (1.84666, 23.8)),
    (INF, 0.0, None),
    (INF, 0.088, None),  # 5: stop
    (-1.851, 0.653, (1.883, 40.8)),
    (-0.983, 0.458, None),
    (-23.602, 0.39, (1.92286, 18.9)),
    (2.159, 1.266, (1.7725, 49.6)),
    (-2.159, 1.392, None),  # 10
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767320B2/table-5")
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
