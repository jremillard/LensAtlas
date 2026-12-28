"""US8767319B2/example-2: camera lens, 10 elements, 85 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 85 / 1.45
HALF_FIELD = 14.272

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.087, 10.1, (1.62299, 58.1)),  # 1
    (368.515, 3.194, None),
    (47.473, 9.0, (1.83481, 42.7)),
    (73.939, 3.786, None),
    (164.321, 2.5, (1.8061, 33.3)),  # 5
    (29.606, 15.69, None),
    (56.641, 3.52, (1.72916, 54.7)),
    (205.821, 2.181, None),
    (INF, 5.982, None),  # 9: stop
    (-38.67, 1.2, (1.68893, 31.2)),  # 10
    (68.753, 5.446, None),
    (-137.34, 3.11, (1.8042, 46.5)),
    (-55.396, 0.15, None),
    (77.865, 8.0, (1.7725, 49.7)),
    (-58.203, 2.0, None),  # 15
    (-58.256, 3.3, (1.90366, 31.3)),
    (-36.511, 1.2, (1.62004, 36.3)),
    (55.467, 2.612, None),
    (93.747, 5.53, (1.83481, 42.7)),
    (-83.109, 41.131907, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767319B2/example-2")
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
