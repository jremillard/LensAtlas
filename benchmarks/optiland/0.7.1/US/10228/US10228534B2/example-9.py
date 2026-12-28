"""US10228534B2/example-9: telephoto lens, 15 elements, 392.57 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.57 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (253.206, 15.7, (1.53172, 48.8)),  # 1
    (-794.645, 80.0, None),
    (120.312, 19.13, (1.43387, 95.1)),
    (-255.664, 0.27, None),
    (-251.994, 4.3, (1.738, 32.3)),  # 5
    (185.815, 2.0, None),
    (78.093, 14.41, (1.43387, 95.1)),
    (395.372, 1.0, None),
    (65.333, 5.0, (1.738, 32.3)),
    (52.898, 55.75, None),  # 10
    (131.577, 5.85, (1.92286, 18.9)),
    (-173.016, 1.8, (2.001, 29.1)),
    (79.693, 5.11, None),
    (INF, 31.55, None),  # 14: stop
    (84.346, 5.2, (1.76385, 48.5)),  # 15
    (-330.244, 1.5, (1.7876, 23.4)),
    (500.351, 6.03, None),
    (119.964, 5.15, (1.84666, 23.8)),
    (-81.582, 1.71, (1.6779, 55.3)),
    (38.192, 3.96, None),  # 20
    (-65.854, 1.63, (1.762, 40.1)),
    (131.367, 11.01, None),
    (595.238, 4.99, (1.51633, 64.1)),
    (-86.999, 10.16, None),
    (76.297, 10.02, (1.6134, 44.3)),  # 25
    (-60.967, 1.91, (1.92286, 18.9)),
    (-120.249, 66.01, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-9")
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
