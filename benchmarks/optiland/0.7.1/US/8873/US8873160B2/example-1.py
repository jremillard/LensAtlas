"""US8873160B2/example-1: telephoto lens, 13 elements, 72.23 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 72.23 / 2.88
HALF_FIELD = 8.615

ROWS = [  # radius, thickness, (index, Abbe number)
    (221.925, 4.5, (1.65262, 40.21)),  # 1
    (-56.848, 0.1, None),
    (57.542, 3.59, (1.64755, 57.96)),
    (-418.348, 1.3, None),
    (-60.491, 1.6, (1.84624, 23.79)),  # 5
    (356.42, 0.1, None),
    (32.467, 4.06, (1.49184, 69.73)),
    (-230.963, 4.95, None),
    (-125.899, 1.2, (1.70704, 55.47)),
    (20.165, 3.02, None),  # 10
    (-50.372, 1.2, (1.65856, 32)),
    (18.484, 3.07, (1.8419, 25.4)),
    (-99.983, 12.44, None),
    (INF, 8.0, None),  # 14: stop
    (84.248, 2.96, (1.59429, 60.87)),  # 15
    (-35.357, 0.1, None),
    (35.942, 4.0, (1.66755, 57.05)),
    (-22.599, 1.2, (1.84666, 23.78)),
    (-263.159, 0.14, None),
    (112.142, 1.2, (1.72763, 54.75)),  # 20
    (18.598, 19.57, None),
    (-25.0, 1.2, (1.48826, 70.17)),
    (40.0, 4.5, (1.87378, 34.67)),
    (-36.507, 16.58, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-1")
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
