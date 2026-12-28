"""US8237842B2/table-1: wide-angle lens, 6 elements, 10 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10 / 2
HALF_FIELD = 77.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.61733, 5.11843, (1.863632, 40.766)),  # 1
    (19.67182, 5.46183, None),
    (38.11564, 4.98634, (1.863632, 40.766)),
    (12.86968, 9.39515, None),
    (42.74427, 14.83475, (1.904013, 17.984)),  # 5
    (-105.04955, 4.90516, None),
    (INF, 0.42654, None),  # 7: stop
    (554.40139, 3.83882, (1.904013, 17.984)),
    (14.33586, 14.92874, (1.757942, 49.599)),
    (-28.51705, 0.42654, None),  # 10
    (34.708, 9.70419, (1.88704, 20.881)),
    (-577.5101, 21.11575, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8237842B2/table-1")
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
