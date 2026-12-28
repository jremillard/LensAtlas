"""US10254520B2/example-2: camera lens, 16 elements, 79.99 mm, f/4.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 79.99 / 4.77
HALF_FIELD = 15.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (132.379, 5.582, (1.59319, 67.9)),  # 1
    (-141.786, 1.0, (1.95, 29.37)),
    (-289.688, 1.0, None),
    (260.411, 1.0, (1.603, 65.44)),
    (49.251, 4.145, None),  # 5
    (-183.001, 2.112, (1.84666, 23.8)),
    (-78.823, 5.929, None),
    (-76.924, 1.0, (1.49782, 82.57)),
    (114.526, 30.888, None),
    (39.151, 2.066, (1.7552, 27.57)),  # 10
    (61.977, 4.738, None),
    (-33.49, 3.682, (1.902, 25.26)),
    (-20.411, 1.0, (1.79504, 28.69)),
    (-96.289, 11.661, None),
    (INF, 1.0, None),  # 15: stop
    (109.097, 3.528, (1.7859, 44.17)),
    (-101.454, 0.694, None),
    (120.761, 1.0, (1.834, 37.18)),
    (30.639, 6.308, (1.49782, 82.57)),
    (-110.561, 32.16, None),  # 20
    (-39.642, 1.0, (1.74077, 27.74)),
    (-60.559, 0.1, None),
    (49.953, 7.784, (1.59319, 67.9)),
    (-136.144, 1.0, None),
    (135.022, 1.0, (1.72, 43.61)),  # 25
    (45.084, 8.56, None),
    (151.175, 1.873, (1.84666, 23.8)),
    (-835.27, 38.079, None),
    (-29.388, 1.0, (1.456, 91.36)),
    (-45.581, 39.004766, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254520B2/example-2")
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
