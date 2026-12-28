"""US8237842B2/example-4: wide-angle lens, 6 elements, 10 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 10 / 2
HALF_FIELD = 74.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.26376, 5.26332, (1.772499, 49.599)),  # 1
    (15.90444, 14.91274, None),
    (63.02606, 4.3861, (1.5168, 64.119)),
    (13.16049, 5.87737, None),
    (INF, 0.92108, None),  # 5
    (39.16568, 15.13204, (1.84666, 23.778)),
    (-39.16568, 0.43861, None),
    (INF, 3.07027, None),  # 8: stop
    (-99.87062, 4.3861, (1.92286, 18.897)),
    (14.74168, 13.72849, (1.772499, 49.599)),  # 10
    (-27.63638, 0.87722, None),
    (35.64934, 8.7722, (1.804, 46.571)),
    (INF, 20.91381, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8237842B2/example-4")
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
