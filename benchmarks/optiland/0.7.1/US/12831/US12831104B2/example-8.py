"""US12831104B2/example-8: camera lens, 8 elements, 82.01 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 82.01 / 2.05
HALF_FIELD = 16.3765

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.76, 5.102, (1.755, 52.32)),  # 1
    (207.7589, 0.1, None),
    (43.397, 4.415, (1.618, 63.33)),
    (120.3692, 0.1, None),
    (35.5101, 6.189, (1.5928, 68.62)),  # 5
    (-216.6911, 2.098, (1.9053, 35.04)),
    (28.2895, 5.24, None),
    (INF, 1.985, None),  # 8: stop
    (5405.8128, 1.0, (1.4875, 70.23)),
    (35.3627, 16.324, None),  # 10
    (41.256, 9.0, (1.5174, 52.43)),
    (-51.983, 10.523, None),
    (98.4043, 2.467, (1.859, 22.73)),
    (222.898, 5.552, None),
    (-31.6093, 3.0, (1.8502, 30.05)),  # 15
    (-173.6461, 14.0, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 1.335328, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-8")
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
