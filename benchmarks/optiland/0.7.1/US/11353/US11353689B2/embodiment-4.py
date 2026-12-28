"""US11353689B2/embodiment-4: camera lens, 14 elements, 80.55 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 80.55 / 1.95
HALF_FIELD = 18.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (97.293, 6.5, (1.90525, 35.04)),  # 1
    (215.832, 1.5, None),
    (54.836, 4.416, (1.883, 40.76)),
    (79.859, 0.4, None),
    (34.329, 6.788, (1.53775, 74.7)),  # 5
    (125.255, 4.5, (1.738, 32.33)),
    (27.129, 5.081, None),
    (612.768, 10.5, (1.53775, 74.7)),
    (-54.483, 3.8, (1.834, 37.21)),
    (-136.953, 4.193, None),  # 10
    (INF, 5.549, None),  # 11: stop
    (-55.556, 2.0, (1.69895, 30.13)),
    (-227.706, 8.574, (1.883, 40.76)),
    (-71.687, 0.3, None),
    (204.756, 1.8, (1.56732, 42.82)),  # 15
    (67.611, 8.051, (1.90525, 35.04)),
    (142.857, 2.133, None),
    (627.191, 4.192, (1.72916, 54.68)),
    (-100.0, 1.488, None),
    (160.224, 8.851, (1.883, 40.76)),  # 20
    (-34.561, 2.2, (1.60342, 38.03)),
    (134.531, 6.671, None),
    (-35.0, 2.5, (1.62004, 36.26)),
    (-134.495, 18.2, None),
    (INF, 1.8, (1.5168, 64.2)),  # 25
    (INF, 0.5, None),
    (INF, 0.0376, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11353689B2/embodiment-4")
lens.surfaces.add(index=0, thickness=INF)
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
