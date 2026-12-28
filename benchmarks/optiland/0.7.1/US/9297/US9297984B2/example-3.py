"""US9297984B2/example-3: telephoto lens, 18 elements, 294.032 mm, f/4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 294.032 / 4.09
HALF_FIELD = 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (211.537, 5.2, (1.48749, 70.23)),  # 1
    (2910.618, 18.098, None),
    (65.0, 11.0, (1.48749, 70.23)),
    (588.917, 2.0, (1.7725, 49.6)),
    (212.141, 31.5, None),  # 5
    (69.815, 2.0, (1.8044, 39.59)),
    (37.924, 9.2, (1.43875, 94.93)),
    (434.246, 1.711, None),
    (INF, 0.1, None),
    (43.603, 8.5, (1.43875, 94.93)),  # 10
    (-161.049, 2.0, (1.7725, 49.6)),
    (55.257, 2.0, None),
    (INF, 9.352, None),
    (307.448, 3.0, (1.8081, 22.76)),
    (-274.895, 10.557, None),  # 15
    (INF, 8.545, None),  # 16: stop
    (280.313, 2.6, (1.834, 37.16)),
    (-65.868, 0.1, None),
    (-65.868, 0.9, (1.755, 52.32)),
    (30.383, 21.268, None),  # 20
    (26.08, 1.0, (1.84666, 23.78)),
    (19.668, 4.9, (1.53996, 59.46)),
    (168.839, 0.1, None),
    (INF, 4.218, None),
    (97.746, 3.3, (1.84666, 23.78)),  # 25
    (-40.187, 0.1, None),
    (-40.187, 0.9, (1.7725, 49.6)),
    (22.475, 3.722, None),
    (-33.295, 0.8, (1.72916, 54.68)),
    (241.876, 5.718, None),  # 30
    (52.47, 5.5, (1.6398, 34.46)),
    (-54.148, 3.779, None),
    (57.978, 7.0, (1.53172, 48.84)),
    (-31.015, 1.5, (1.92286, 18.9)),
    (-71.45, 36.300854, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9297984B2/example-3")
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
