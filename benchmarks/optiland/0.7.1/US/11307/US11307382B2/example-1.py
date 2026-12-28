"""US11307382B2/example-1: camera lens, 12 elements, 82.79 mm, f/1.86. Optiland 0.7.1.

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
HALF_FIELD = 14.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.67, 3.89, (1.60311, 60.6)),  # 1
    (-13453.197, 0.15, None),
    (40.964, 6.24, (1.497, 81.5)),
    (152.598, 9.64, None),
    (35.061, 4.1, (1.59282, 68.6)),  # 5
    (77.304, 1.29, None),
    (306.296, 1.2, (1.72825, 28.5)),
    (29.098, 10.1, None),
    (INF, 2.42, None),  # 9: stop
    (81.557, 2.46, (1.90043, 37.4)),  # 10
    (-367.944, 1.47, None),
    (-3014.564, 1.2, (1.64769, 33.8)),
    (57.651, 2.98, None),
    (-197.606, 2.79, (1.92286, 20.9)),
    (-37.449, 1.0, (1.72047, 34.7)),  # 15
    (46.613, 3.18, None),
    (54.242, 5.78, (1.67003, 47.2)),
    (-68.72, 1.54, None),
    (-38.31, 1.4, (1.56732, 42.8)),
    (82.874, 0.82, None),  # 20
    (48.826, 9.38, (1.7725, 49.6)),
    (-51.165, 10.69, None),
    (-31.058, 1.6, (1.84666, 23.8)),
    (-64.222, 15.894259, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-1")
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
