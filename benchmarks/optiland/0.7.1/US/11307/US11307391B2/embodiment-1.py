"""US11307391B2/embodiment-1: camera lens, 9 elements, 82.451 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 82.451 / 2.88
HALF_FIELD = 14.655

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.693, 5.728, (1.84666, 23.78)),  # 1
    (197.291, 0.398, None),
    (21.405, 6.088, (1.497, 81.61)),
    (-291.22, 1.0, (1.85478, 24.8)),
    (16.733, 4.978, None),  # 5
    (20.239, 4.416, (1.497, 81.61)),
    (-509.327, 1.816, None),
    (325.013, 1.0, (1.85478, 24.8)),
    (27.486, 4.548, None),
    (INF, 7.124, None),  # 10: stop
    (308.154, 3.526, (1.85478, 24.8)),
    (-25.988, 1.969, None),
    (-41.452, 1.0, (1.5168, 64.2)),
    (59.331, 4.482, None),
    (-14.77, 1.0, (1.72916, 54.67)),  # 15
    (-34.465, 0.3, None),
    (57.18, 5.094, (1.5168, 64.2)),
    (-65.667, 21.534, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307391B2/embodiment-1")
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
