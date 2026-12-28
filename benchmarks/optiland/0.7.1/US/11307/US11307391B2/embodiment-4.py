"""US11307391B2/embodiment-4: telephoto lens, 10 elements, 128.082 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent
EPD = 128.082 / 3.6
HALF_FIELD = 9.474

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.19, 5.198, (1.84666, 23.78)),  # 1
    (156.551, 0.3, None),
    (28.77, 6.06, (1.497, 81.61)),
    (144.391, 1.507, (1.85478, 24.8)),
    (23.089, 6.422, None),  # 5
    (32.425, 6.403, (1.497, 81.61)),
    (-46.56, 1.251, (1.56732, 42.84)),
    (-343.279, 1.798, None),
    (-7457.701, 1.14, (1.8061, 33.27)),
    (56.08, 6.528, None),  # 10
    (INF, 14.427, None),  # 11: stop
    (150.9, 3.874, (1.72047, 34.71)),
    (-22.839, 1.0, (1.5168, 64.2)),
    (66.523, 15.153, None),
    (-19.546, 1.185, (1.72916, 54.67)),  # 15
    (-55.459, 1.19, None),
    (115.254, 4.725, (1.5168, 64.2)),
    (-51.434, 30.71, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307391B2/embodiment-4")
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
