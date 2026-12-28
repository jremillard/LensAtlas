"""US11480774B2/example-3: camera lens, 12 elements, 82.5 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 82.5 / 2.06
HALF_FIELD = 14.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.246, 5.05, (1.618, 63.4)),  # 1
    (-323.325, 8.35, None),
    (38.289, 4.78, (1.59522, 67.7)),
    (155.41, 1.45, None),
    (-350.261, 1.6, (1.72047, 34.7)),  # 5
    (72.603, 4.54, None),
    (35.545, 1.5, (1.74077, 27.8)),
    (28.338, 5.81, None),
    (INF, 2.29, None),  # 9: stop
    (261.773, 1.3, (1.76182, 26.5)),  # 10
    (57.934, 3.42, (1.83481, 42.7)),
    (-113.211, 2.29, None),
    (-131.68, 1.15, (1.74077, 27.8)),
    (40.684, 0.57, None),
    (57.027, 2.03, (2.001, 29.1)),  # 15
    (302.963, 2.19, None),
    (-349.896, 2.82, (1.92286, 20.9)),
    (-36.156, 1.0, (1.801, 35)),
    (54.226, 9.74, None),
    (52.403, 8.81, (1.7725, 49.6)),  # 20
    (-64.021, 14.7, None),
    (-37.641, 1.75, (1.84666, 23.8)),
    (-112.295, 14.92, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480774B2/example-3")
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
