"""US9158096B2/table-5: telephoto lens, 10 elements, 44.77 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 44.77 / 1.8
HALF_FIELD = 6.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (115.356, 3.332, (1.48749, 70.4)),  # 1
    (-115.353, 1.988, None),
    (37.571, 3.958, (1.497, 81.6)),
    (187.856, 0.1, None),
    (17.235, 4.854, (1.43875, 95)),  # 5
    (76.924, 2.833, None),
    (-281.464, 1.0, (1.8, 29.9)),
    (40.358, 2.513, None),
    (19.891, 0.8, (1.83481, 42.7)),
    (9.024, 4.257, (1.6516, 58.5)),  # 10
    (-110.946, 2.0, None),
    (-219.392, 1.931, (1.84666, 23.8)),
    (-14.394, 1.0, (1.70154, 41.2)),
    (8.389, 3.255, None),
    (INF, 1.495, None),  # 15: stop
    (75.119, 1.0, (1.834, 37.3)),
    (7.087, 3.0, (1.883, 40.8)),
    (-47.869, 7.0, None),
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 2.710369, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9158096B2/table-5")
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
