"""US11314066B2/example-6: camera lens, 16 elements, 72.1 mm, f/4.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 72.1 / 4.74
HALF_FIELD = 17.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (829.7998, 3.542, (1.48749, 70.32)),  # 1
    (-352.7135, 0.2, None),
    (102.392, 1.7, (1.6727, 32.18)),
    (65.2892, 8.627, (1.497, 81.73)),
    (-4480.397, 2.0, None),  # 5
    (-331.7733, 1.0, (1.7725, 49.62)),
    (47.4606, 2.12, None),
    (45.4437, 2.785, (1.80518, 25.45)),
    (90.1171, 3.854, None),
    (-70.4901, 1.0, (1.67003, 47.14)),  # 10
    (34.7167, 3.536, (1.7552, 27.57)),
    (116.6754, 43.058, None),
    (100.8918, 3.65, (1.8061, 40.97)),
    (-72.8434, 0.2, None),
    (48.3355, 4.843, (1.497, 81.73)),  # 15
    (-53.3052, 1.443, (1.85026, 32.35)),
    (226.4472, 1.323, None),
    (INF, 21.601, None),  # 18: stop
    (56.3197, 4.471, (1.5168, 63.88)),
    (-38.8956, 1.0, (1.801, 34.92)),  # 20
    (-92.0195, 2.0, None),
    (513.7755, 3.255, (1.85026, 32.35)),
    (39.1334, 11.246, None),
    (-52.5225, 4.182, (1.71736, 29.57)),
    (-30.1949, 16.489, None),  # 25
    (-25.8031, 1.873, (1.816, 46.59)),
    (-90.1071, 0.2, None),
    (139.7088, 3.802, (1.79504, 28.69)),
    (-94.4559, 38.321289, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314066B2/example-6")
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
