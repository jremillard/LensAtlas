"""US9405108B2/example-2: camera lens, 15 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 31.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.7579, 4.344, (1.62299, 58.16)),  # 1
    (467.3392, 0.053, None),
    (33.115, 1.076, (1.618, 63.33)),
    (16.2843, 6.223, None),
    (-96.8726, 0.861, (1.8, 29.84)),  # 5
    (29.3536, 12.664, None),
    (-94.9873, 2.153, (1.618, 63.33)),
    (44.2696, 6.331, None),
    (-80.5721, 1.728, (1.618, 63.33)),
    (42.6826, 4.694, (1.53172, 48.84)),  # 10
    (-25.0831, 18.299, None),
    (27.2603, 2.418, (1.62004, 36.26)),
    (383.5231, 0.0, None),
    (25.6143, 0.807, (1.497, 81.54)),
    (17.5732, 29.989, None),  # 15
    (INF, 7.399, None),  # 16: stop
    (161.0274, 3.875, (1.497, 81.54)),
    (-14.719, 0.054, None),
    (-14.7218, 0.538, (1.7725, 49.6)),
    (-21.1206, 0.269, None),  # 20
    (26.7946, 0.538, (1.62004, 36.26)),
    (17.175, 3.28, None),
    (-12.6915, 0.935, (1.7725, 49.6)),
    (28.6702, 4.026, (1.497, 81.54)),
    (-20.9505, 0.0, None),  # 25
    (78.4969, 5.248, (1.497, 81.54)),
    (-17.114, 0.27, None),
    (36.5091, 3.039, (1.497, 81.54)),
    (-110.3778, 9.687, None),
    (INF, 37.668, (1.51633, 64.14)),  # 30
    (INF, 1.614, (1.50847, 61.19)),
    (INF, 0.005031, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405108B2/example-2")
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
