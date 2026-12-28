"""US8427763B2/table-7: camera lens, 9 elements, 32 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 32 / 1.2
HALF_FIELD = 14.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.3452, 3.29, (1.497, 81.54)),  # 1
    (223.9692, 0.1, None),
    (28.3068, 3.84, (1.5924, 68.36)),
    (127.2352, 0.1, None),
    (20.6648, 5.85, (1.816, 46.62)),  # 5
    (23.4794, 1.55, None),
    (46.6282, 1.47, (1.6727, 32.1)),
    (11.4452, 4.07, None),
    (INF, 5.02, None),  # 9: stop
    (-12.5129, 1.0, (1.6989, 30.13)),  # 10
    (77.833, 6.92, (1.883, 40.76)),
    (-21.0744, 0.1, None),
    (174.0421, 3.16, (1.755, 52.32)),
    (-39.3712, 0.1, None),
    (34.3162, 4.76, (1.883, 40.76)),  # 15
    (-36.3229, 1.3, (1.7618, 26.52)),
    (61.422, 8.64, None),
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),  # 20
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-7")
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
