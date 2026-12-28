"""US11372206B2/example-5: camera lens, 17 elements, 99.75 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 99.75 / 2.92
HALF_FIELD = 12.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (143.802, 5.39, (1.6968, 55.5)),  # 1
    (-120.679, 0.2, None),
    (56.196, 3.79, (1.72916, 54.7)),
    (314.257, 1.38, None),
    (-255.844, 1.2, (1.92286, 18.9)),  # 5
    (220.01, 1.0, None),
    (57.172, 1.2, (1.95375, 32.3)),
    (31.056, 1.81, None),
    (31.982, 5.32, (1.59522, 67.7)),
    (-268.045, 1.74, None),  # 10
    (-103.641, 0.9, (1.804, 46.5)),
    (32.033, 5.37, None),
    (-85.685, 0.9, (1.51823, 58.9)),
    (38.727, 3.2, (1.95906, 17.5)),
    (225.083, 33.53, None),  # 15
    (INF, 1.3, None),  # 16: stop
    (124.193, 5.74, (1.59522, 67.7)),
    (-47.911, 0.2, None),
    (55.941, 7.8, (1.59522, 67.7)),
    (-35.16, 0.94, (1.84666, 23.8)),  # 20
    (-89.24, 3.46, None),
    (-52.63, 0.99, (1.83481, 42.7)),
    (45.601, 12.37, None),
    (106.338, 6.96, (1.5927, 35.3)),
    (-36.345, 33.46, None),  # 25
    (-32.727, 3.51, (1.5927, 35.3)),
    (-23.215, 1.21, (2.00069, 25.5)),
    (-82.446, 3.17, None),
    (-32.333, 1.5, (1.673, 38.1)),
    (-42.156, 0.2, None),  # 30
    (-49.146, 4.74, (1.8515, 40.8)),
    (-29.414, 14.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372206B2/example-5")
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
