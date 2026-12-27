"""US12601898B2/example-2: telephoto lens, 14 elements, 145.65 mm, f/6.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 145.65 / 6.49
HALF_FIELD = 10.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.1777, 1.9202, (1.91082, 35.25)),  # 1
    (133.4793, 0.1, None),
    (21.3758, 4.497, (1.497, 81.54)),
    (277.0688, 1.495, None),
    (-58.9789, 1.4996, (1.816, 46.55)),  # 5
    (107.5133, 2.7786, (1.56732, 42.82)),
    (-45.3891, 0.2471, None),
    (40.7613, 1.5916, (1.91082, 35.25)),
    (13.5126, 3.534, (1.497, 81.54)),
    (99.6724, 1.4999, None),  # 10
    (INF, 1.5002, None),  # 11: stop
    (27.5796, 5.0088, (1.58144, 40.75)),
    (58.1176, 1.0001, (1.816, 46.55)),
    (20.3966, 10.4823, None),
    (-60.9164, 2.1212, (1.85026, 32.3)),  # 15
    (-10.5918, 1.5102, (1.816, 46.55)),
    (27.5619, 1.7036, None),
    (26.0103, 4.3893, (1.58144, 40.91)),
    (-16.5982, 1.5003, (1.72916, 54.67)),
    (69.632, 5.709, None),  # 20
    (48.3476, 6.2074, (1.62589, 35.71)),
    (-35.3985, 4.5714, None),
    (-24.7743, 1.4004, (1.94595, 17.98)),
    (-45.5303, 30.0388, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 0.077412, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12601898B2/example-2")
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
