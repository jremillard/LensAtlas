"""US8363333B2/table-7: camera lens, 13 elements, 88 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 88 / 2.9
HALF_FIELD = 21.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.475, 4.2, (1.834, 37.3)),  # 1
    (33.521, 16.359, None),
    (826.773, 4.048, (1.8042, 46.5)),
    (-189.499, 1.165, None),
    (127.303, 3.745, (1.72916, 54.7)),  # 5
    (1173.435, 0.1, None),
    (61.131, 4.369, (1.48749, 70.4)),
    (176.636, 4.0, None),
    (-236.104, 1.5, (1.651, 56.2)),
    (47.633, 6.757, None),  # 10
    (-56.188, 2.7, (1.6398, 34.6)),
    (49.654, 11.371, (1.834, 37.3)),
    (-49.586, 19.052, None),
    (INF, 30.688, None),  # 14: stop
    (169.303, 5.062, (1.497, 81.6)),  # 15
    (-75.857, 0.1, None),
    (71.42, 6.892, (1.618, 63.4)),
    (-70.655, 4.0, (1.84666, 23.8)),
    (2036.631, 2.0, None),
    (147.175, 1.5, (1.744, 44.9)),  # 20
    (41.197, 2.339, None),
    (81.525, 2.0, (1.6968, 55.5)),
    (48.057, 1.828, None),
    (45.627, 5.545, (1.80518, 25.5)),
    (88.884, 67.98655, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8363333B2/table-7")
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
