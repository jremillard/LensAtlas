"""US12032153B2/example-2: wide-angle lens, 5 elements, 1 mm, f/4.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 11.9
STOP = 5
EPD = 1 / 4.58
HALF_FIELD = 68.3

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.358, (1.88815, 40.76)),  # 1
    (0.8418, 1.0696, None),
    (4.3245, 1.3426, (1.88815, 40.76)),
    (-2.4723, 0.0448, None),
    (INF, 0.0448, None),  # 5: stop
    (INF, 0.5967, (1.523, 65.13)),
    (INF, 0.7107, None),
    (5.0719, 1.268, (1.88815, 40.76)),
    (-1.3779, 0.4475, (1.97189, 17.47)),
    (-4.9503, 0.6742, None),  # 10
    (5.2211, 0.895, (1.51825, 64.14)),
    (INF, 0.0149, (1.515, 64)),
    (INF, 0.7459, (1.6135, 50.49)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US12032153B2/example-2")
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
