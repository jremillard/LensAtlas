"""US9297984B2/example-4: telephoto lens, 17 elements, 499.265 mm, f/4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 499.265 / 4.06
HALF_FIELD = 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (226.165, 11.472, (1.48749, 70.23)),  # 1
    (1418.036, 11.054, None),
    (96.639, 22.959, (1.497, 81.54)),
    (-31790.114, 0.17, None),
    (3899.372, 3.401, (1.83481, 42.71)),  # 5
    (330.026, 37.415, None),
    (99.381, 3.401, (1.79952, 42.22)),
    (53.297, 19.514, (1.43875, 94.93)),
    (-481.418, 2.721, None),
    (194.345, 10.696, (1.7552, 27.51)),  # 10
    (-115.087, 3.402, (1.91082, 35.25)),
    (221.94, 3.949, None),
    (-344.287, 2.551, (1.7859, 44.2)),
    (2098.137, 27.211, None),
    (INF, 10.204, None),  # 15: stop
    (481.059, 3.741, (1.84666, 23.78)),
    (-212.365, 0.17, None),
    (-187.876, 1.531, (1.80139, 45.45)),
    (65.157, 42.631, None),
    (67.689, 1.701, (1.92286, 18.9)),  # 20
    (37.526, 8.44, (1.58267, 46.42)),
    (-232.367, 0.17, None),
    (INF, 5.102, None),
    (190.499, 5.102, (1.84666, 23.78)),
    (-81.096, 0.17, None),  # 25
    (-88.216, 1.531, (1.804, 46.57)),
    (42.496, 8.578, None),
    (-64.567, 1.361, (1.6968, 55.53)),
    (131.56, 5.612, None),
    (161.565, 5.77, (1.72342, 37.95)),  # 30
    (-139.595, 0.17, None),
    (94.408, 9.354, (1.51633, 64.14)),
    (-86.751, 66.647612, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9297984B2/example-4")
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
