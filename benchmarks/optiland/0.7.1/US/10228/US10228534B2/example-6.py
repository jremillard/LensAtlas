"""US10228534B2/example-6: telephoto lens, 15 elements, 489.05 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 489.05 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (303.613, 11.69, (1.54814, 45.8)),  # 1
    (-720.087, 95.0, None),
    (145.704, 14.21, (1.43387, 95.1)),
    (-228.748, 0.3, None),
    (-214.415, 3.5, (1.7495, 35.3)),  # 5
    (190.939, 2.0, None),
    (78.997, 14.38, (1.43387, 95.1)),
    (1108.619, 1.0, None),
    (54.119, 3.5, (1.738, 32.3)),
    (47.476, 66.65, None),  # 10
    (87.668, 4.79, (1.80809, 22.8)),
    (171.534, 2.0, (1.91082, 35.3)),
    (66.228, 7.96, None),
    (INF, 24.52, None),  # 14: stop
    (76.142, 1.85, (1.90366, 31.3)),  # 15
    (75.6, 3.27, (1.53775, 74.7)),
    (778.003, 2.0, None),
    (123.763, 3.56, (1.84666, 23.8)),
    (-70.153, 1.61, (1.7725, 49.6)),
    (41.736, 3.54, None),  # 20
    (-68.635, 1.5, (1.91082, 35.3)),
    (-1082.263, 4.25, None),
    (-62.341, 2.4, (1.673, 38.1)),
    (-48.987, 31.15, None),
    (107.183, 8.24, (1.673, 38.1)),  # 25
    (-54.39, 1.8, (1.80809, 22.8)),
    (-153.673, 94.42, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-6")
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
