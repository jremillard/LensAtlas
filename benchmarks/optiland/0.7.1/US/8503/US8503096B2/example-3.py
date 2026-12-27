"""US8503096B2/example-3: camera lens, 10 elements, 12.298 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 12.298 / 1.86
HALF_FIELD = 41.3302

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.8727, 1.2, (1.83481, 42.7)),  # 1
    (11.2002, 5.7433, None),
    (39.1419, 1.2, (1.48749, 70.4)),
    (15.8172, 9.22, None),
    (40.1902, 5.8, (1.48749, 70.4)),  # 5
    (-17.3659, 0.25, None),
    (16.9963, 2.2344, (1.92286, 20.9)),
    (23.3304, 0.15, None),
    (14.2718, 0.9, (1.48749, 70.4)),
    (9.4987, 5.6, None),  # 10
    (INF, 4.1422, None),  # 11: stop
    (-13.2003, 0.77, (1.90348, 23.3)),
    (54.1653, 3.555, (1.83481, 42.7)),
    (-16.7149, 0.15, None),
    (46.7482, 2.9861, (1.83481, 42.7)),  # 15
    (-37.7357, 1.51, None),
    (29.0412, 0.8, (1.84666, 23.8)),
    (15.1552, 5.1969, None),
    (27.8857, 3.8129, (1.719, 53.1)),
    (-71.1132, 16.556928, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8503096B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
