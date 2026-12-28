"""US11307382B2/example-7: camera lens, 13 elements, 82.79 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 82.79 / 1.86
HALF_FIELD = 14.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (117.345, 3.86, (1.60311, 60.6)),  # 1
    (-1761.216, 0.15, None),
    (40.828, 6.33, (1.497, 81.5)),
    (158.671, 9.37, None),
    (35.845, 3.99, (1.59282, 68.6)),  # 5
    (76.461, 1.43, None),
    (421.299, 1.2, (1.69895, 30.1)),
    (29.235, 10.28, None),
    (INF, 2.28, None),  # 9: stop
    (85.074, 1.2, (1.85478, 24.8)),  # 10
    (48.139, 3.42, (1.91082, 35.3)),
    (-314.625, 1.48, None),
    (760.079, 1.2, (1.69895, 30.1)),
    (55.173, 2.93, None),
    (-218.16, 2.72, (1.92286, 20.9)),  # 15
    (-37.679, 1.0, (1.72047, 34.7)),
    (44.097, 2.72, None),
    (57.038, 5.27, (1.66998, 39.3)),
    (-70.744, 1.6, None),
    (-36.896, 1.4, (1.57501, 41.5)),  # 20
    (93.293, 0.42, None),
    (47.909, 9.45, (1.7725, 49.6)),
    (-47.516, 9.77, None),
    (-29.905, 1.6, (1.84666, 23.8)),
    (-59.414, 16.257906, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-7")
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
