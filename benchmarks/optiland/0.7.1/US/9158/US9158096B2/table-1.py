"""US9158096B2/table-1: telephoto lens, 10 elements, 44.65 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 44.65 / 1.8
HALF_FIELD = 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (120.745, 2.667, (1.48749, 70.4)),  # 1
    (-354.036, 0.2, None),
    (28.549, 4.34, (1.497, 81.6)),
    (142.74, 0.1, None),
    (16.929, 5.32, (1.497, 81.6)),  # 5
    (84.29, 2.267, None),
    (96.687, 1.0, (1.6398, 34.6)),
    (12.245, 2.846, None),
    (15.672, 0.8, (1.83481, 42.7)),
    (8.858, 3.767, (1.7725, 49.6)),  # 10
    (40.68, 3.443, None),
    (508.805, 2.174, (1.834, 37.3)),
    (-10.478, 0.8, (1.8042, 46.5)),
    (11.136, 3.634, None),
    (INF, 3.901, None),  # 15: stop
    (34.37, 0.8, (1.75211, 25)),
    (14.492, 2.33, (1.883, 40.8)),
    (-40.717, 7.0, None),
    (INF, 1.1, (1.51633, 64.1)),
    (INF, 2.351554, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9158096B2/table-1")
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
