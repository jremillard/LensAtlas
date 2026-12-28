"""US11576564B2/example-10: wide-angle lens, 6 elements, 1 mm, f/2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 23.2251
STOP = 7
EPD = 1 / 2.98
HALF_FIELD = 80.501

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.5806, (1.88815, 40.76)),  # 1
    (1.5793, 2.0327, None),
    (-4.2228, 1.7187, (1.97189, 17.47)),
    (-4.2228, 0.3484, None),
    (INF, 0.929, (1.49557, 75)),  # 5
    (INF, 0.0697, None),
    (INF, 0.4767, None),  # 7: stop
    (-46.96, 1.8116, (1.88815, 40.76)),
    (-4.7495, 0.902, None),
    (6.2735, 1.5793, (1.75844, 52.32)),  # 10
    (-3.3749, 0.6968, (1.97189, 17.47)),
    (-68.3554, 0.588, None),
    (3.3625, 2.9031, (1.51825, 64.14)),
    (INF, 0.0232, (1.515, 64)),
    (INF, 0.8129, (1.507, 63.26)),  # 15
    (INF, 0.001389, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US11576564B2/example-10")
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
