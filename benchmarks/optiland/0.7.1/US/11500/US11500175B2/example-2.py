"""US11500175B2/example-2: telephoto lens, 14 elements, 150 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 150 / 1.85
HALF_FIELD = 8.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (156.397, 8.7, (1.618, 63.4)),  # 1
    (-596.93, 0.15, None),
    (98.758, 7.6, (1.618, 63.4)),
    (349.28, 0.15, None),
    (62.12, 17.1, (1.43875, 94.7)),  # 5
    (-153.681, 2.7, (1.738, 32.3)),
    (126.09, 0.3, None),
    (46.522, 9.3, (1.497, 81.5)),
    (138.993, 1.5, None),
    (128.047, 4.9, (1.95906, 17.5)),  # 10
    (552.619, 0.1, None),
    (124.485, 2.0, (1.83481, 42.7)),
    (32.185, 6.1, None),
    (1000.738, 1.8, (1.804, 46.6)),
    (42.828, 12.9, None),  # 15
    (INF, 4.9, None),  # 16: stop
    (-121.55, 2.5, (1.84666, 23.8)),
    (-83.173, 31.5, None),
    (81.632, 1.8, (1.84666, 23.8)),
    (42.177, 7.8, (1.6968, 55.5)),  # 20
    (1000.983, 0.15, None),
    (62.883, 6.5, (1.6968, 55.5)),
    (-407.497, 1.0, None),
    (262.582, 5.4, (1.85025, 30.1)),
    (-80.645, 1.9, (1.76385, 48.5)),  # 25
    (52.606, 26.23, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11500175B2/example-2")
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
