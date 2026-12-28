"""US9557539B2/table-9: camera lens, 9 elements, 20 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 20 / 2.8
HALF_FIELD = 14.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.963, 1.0, (1.62041, 60.3)),  # 1
    (11.203, 6.606, None),
    (14.561, 3.018, (1.7725, 49.6)),
    (-55.473, 0.1, None),
    (16.848, 2.111, (1.7725, 49.6)),  # 5
    (26.541, 1.142, None),
    (-53.663, 1.0, (1.6134, 44.3)),
    (8.768, 2.964, None),
    (-8.646, 1.0, (1.54814, 45.8)),
    (12.764, 3.301, (1.43875, 95)),  # 10
    (-9.766, 0.1, None),
    (23.472, 2.584, (1.618, 63.4)),
    (-19.071, 1.8, None),
    (INF, 2.1, None),  # 14: stop
    (68.674, 1.0, (1.60342, 38)),  # 15
    (12.356, 2.132, None),
    (13.953, 3.008, (1.62041, 60.3)),
    (-262.977, 12.984, None),
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 0.996668, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557539B2/table-9")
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
