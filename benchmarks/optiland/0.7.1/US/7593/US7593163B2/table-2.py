"""US7593163B2/table-2: telephoto lens, 11 elements, 149.5 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 149.5 / 2
HALF_FIELD = 4.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (279.889, 9.12, (1.48749, 70.23)),  # 1
    (-653.223, 0.2, None),
    (86.709, 10.53, (1.497, 81.54)),
    (672.762, 3.06, None),
    (-372.773, 4.46, (1.78472, 25.68)),  # 5
    (115.609, 7.86, None),
    (103.086, 11.7, (1.43875, 94.93)),
    (-247.813, 1.0, None),
    (89.628, 12.3, (1.78472, 25.68)),
    (-137.907, 3.85, (1.744, 44.78)),  # 10
    (80.187, 29.7593, None),
    (36.976, 9.0, (1.6228, 57.05)),
    (548.969, 5.19, (1.71736, 29.52)),
    (30.722, 3.1, None),
    (55.913, 4.4, (1.80518, 25.42)),  # 15
    (148.254, 3.6, None),
    (INF, 2.5, None),  # 17: stop
    (-672.762, 2.6, (1.60342, 38.03)),
    (38.839, 7.3, None),
    (104.607, 4.2, (1.788, 47.37)),  # 20
    (-301.318, 44.5951, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7593163B2/table-2")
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
