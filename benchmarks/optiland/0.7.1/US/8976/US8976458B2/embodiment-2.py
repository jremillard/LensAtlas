"""US8976458B2/embodiment-2: telephoto lens, 15 elements, 146.205 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 146.205 / 2.91
HALF_FIELD = 4.2181

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.1254, 5.871, (1.84666, 23.8)),  # 1
    (160.8363, 12.9036, None),
    (56.2826, 3.9201, (1.497, 81.6)),
    (120.1215, 0.2, None),
    (38.2059, 6.7907, (1.59349, 67)),  # 5
    (763.5973, 1.6, (2.001, 29.1)),
    (32.8358, 5.6712, None),
    (44.709, 1.3, (1.7495, 35)),
    (27.641, 5.8794, (1.497, 81.6)),
    (253.4558, 2.0, None),  # 10
    (176.0529, 1.05, (1.62041, 60.3)),
    (42.8934, 17.1921, None),
    (INF, 2.0, None),  # 13: stop
    (41.4939, 8.5455, (1.7725, 49.6)),
    (-31.117, 1.0, (1.74077, 27.8)),  # 15
    (20.9533, 2.936, None),
    (39.4873, 3.1293, (1.883, 40.8)),
    (-123.8568, 3.4283, None),
    (-53.3304, 1.2, (1.92286, 20.9)),
    (15.7977, 9.5137, (1.84666, 23.8)),  # 20
    (-22.7716, 0.8, (1.8042, 46.5)),
    (42.748, 7.2754, None),
    (-159.6171, 3.6603, (1.92286, 20.9)),
    (-32.1256, 6.4388, None),
    (-23.2987, 4.8634, (1.59349, 67)),  # 25
    (-20.7332, 39.4102, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976458B2/embodiment-2")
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
