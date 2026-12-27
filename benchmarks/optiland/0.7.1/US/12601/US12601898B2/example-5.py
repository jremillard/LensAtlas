"""US12601898B2/example-5: telephoto lens, 12 elements, 145.61 mm, f/8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 145.61 / 8.25
HALF_FIELD = 10.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (52.8926, 1.5145, (1.91082, 35.25)),  # 1
    (123.9441, 0.0999, None),
    (19.8428, 3.7927, (1.497, 81.54)),
    (142.0566, 1.2131, None),
    (-53.7057, 1.5002, (1.72916, 54.68)),  # 5
    (58.1737, 2.569, (1.54814, 45.78)),
    (-41.2893, 0.1346, None),
    (40.5119, 1.5834, (1.91082, 35.25)),
    (13.8266, 3.1481, (1.497, 81.54)),
    (116.2065, 1.5005, None),  # 10
    (INF, 1.8592, None),  # 11: stop
    (33.1473, 4.7492, (1.703, 52.38)),
    (21.2486, 8.9229, None),
    (-124.2948, 1.5001, (1.7725, 49.61)),
    (28.9818, 1.6142, None),  # 15
    (20.9913, 3.7527, (1.60342, 38.03)),
    (-13.9523, 1.5002, (1.72916, 54.68)),
    (44.696, 10.9657, None),
    (62.5055, 3.5148, (1.84667, 23.79)),
    (-79.2801, 3.8686, None),  # 20
    (-31.3257, 1.4001, (1.94595, 17.98)),
    (-82.0545, 35.6132, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.052966, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12601898B2/example-5")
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
