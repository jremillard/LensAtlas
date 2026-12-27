"""US7924510B2/example-11: camera lens, 6 elements, 5.72 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.72 / 1.5
HALF_FIELD = 27.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-45.5, 0.68491, (1.7725, 49.6)),  # 1
    (6.5206, 3.40389, None),
    (-145.334, 3.99782, (1.801, 35)),
    (-15.6675, 0.23525, None),
    (7.3609, 3.84567, (1.755, 52.3)),  # 5
    (-31.7047, 1.22809, None),
    (INF, 0.69968, None),  # 7: stop
    (-8.4042, 0.61207, (1.9068, 21.2)),
    (8.4042, 0.53848, None),
    (-100.111, 1.84841, (1.83481, 42.7)),  # 10
    (-7.9919, 0.1, None),
    (9.2682, 3.99955, (1.755, 52.3)),
    (-27.5287, 5.600847, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924510B2/example-11")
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
