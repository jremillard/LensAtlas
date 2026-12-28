"""US9519124B2/example-1: telephoto lens, 18 elements, 293.993 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 293.993 / 4.08
HALF_FIELD = 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (241.758, 5.3, (1.48749, 70.23)),  # 1
    (-3746.87, 25.034, None),
    (65.0, 11.0, (1.48749, 70.23)),
    (529.987, 2.0, (1.7725, 49.6)),
    (213.282, 31.856, None),  # 5
    (68.733, 2.0, (1.8044, 39.59)),
    (38.014, 9.2, (1.43875, 94.93)),
    (307.127, 1.0, None),
    (43.349, 8.5, (1.43875, 94.93)),
    (-147.947, 2.0, (1.7725, 49.6)),  # 10
    (56.68, 10.8, None),
    (409.022, 3.3, (1.8, 29.84)),
    (-220.992, 10.5, None),
    (INF, 7.808, None),  # 14: stop
    (396.841, 2.6, (1.834, 37.16)),  # 15
    (-49.446, 0.1, None),
    (-49.446, 0.9, (1.755, 52.32)),
    (29.894, 20.787, None),
    (24.865, 1.0, (1.84666, 23.78)),
    (20.648, 4.9, (1.53996, 59.46)),  # 20
    (137.167, 3.0, None),
    (68.026, 3.3, (1.84666, 23.78)),
    (-55.162, 0.1, None),
    (-55.162, 0.9, (1.7725, 49.6)),
    (21.512, 3.593, None),  # 25
    (-45.346, 0.8, (1.72916, 54.68)),
    (87.853, 3.3, None),
    (40.342, 5.5, (1.6398, 34.46)),
    (-67.272, 2.048, None),
    (43.416, 7.0, (1.53172, 48.84)),  # 30
    (-27.576, 1.5, (1.84666, 23.78)),
    (-220.717, 35.353203, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9519124B2/example-1")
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
