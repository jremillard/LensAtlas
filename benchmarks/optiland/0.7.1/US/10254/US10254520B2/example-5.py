"""US10254520B2/example-5: camera lens, 16 elements, 80 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 80 / 4.1
HALF_FIELD = 14.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (143.937, 6.708, (1.59319, 67.9)),  # 1
    (-137.27, 1.0, (1.95, 29.37)),
    (-264.285, 1.0, None),
    (239.979, 1.0, (1.603, 65.44)),
    (50.245, 4.246, None),  # 5
    (-107.498, 2.354, (1.84666, 23.8)),
    (-65.315, 3.811, None),
    (-76.469, 1.0, (1.49782, 82.57)),
    (117.781, 28.09, None),
    (42.193, 2.805, (1.7552, 27.57)),  # 10
    (82.774, 4.486, None),
    (-33.017, 4.297, (1.902, 25.26)),
    (-20.221, 1.0, (1.79504, 28.69)),
    (-89.946, 13.553, None),
    (INF, 1.0, None),  # 15: stop
    (174.374, 3.8, (1.7859, 44.17)),
    (-83.187, 0.1, None),
    (122.688, 1.0, (1.834, 37.18)),
    (31.155, 6.647, (1.49782, 82.57)),
    (-109.319, 34.099, None),  # 20
    (-35.609, 1.199, (1.74077, 27.74)),
    (-49.798, 0.1, None),
    (52.926, 7.0, (1.59319, 67.9)),
    (-96.479, 4.338, None),
    (210.716, 1.5, (1.72, 43.61)),  # 25
    (47.5, 18.107, None),
    (-105.559, 2.401, (1.84666, 23.8)),
    (-60.905, 22.75, None),
    (-27.59, 1.499, (1.456, 91.36)),
    (-43.138, 39.010736, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254520B2/example-5")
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
