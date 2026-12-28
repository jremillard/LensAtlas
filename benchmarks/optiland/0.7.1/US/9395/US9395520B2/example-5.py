"""US9395520B2/example-5: telephoto lens, 15 elements, 295.915 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 295.915 / 4.1
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (192.006, 5.529, (1.48749, 70.23)),  # 1
    (-759.266, 0.479, None),
    (75.914, 11.157, (1.43875, 94.93)),
    (-749.613, 0.849, None),
    (-1141.99, 1.958, (1.883, 40.76)),  # 5
    (393.624, 18.621, None),
    (69.365, 1.968, (1.83481, 42.71)),
    (43.544, 9.367, (1.497, 81.54)),
    (346.336, 20.517, None),
    (-251.866, 3.284, (1.74077, 27.79)),  # 10
    (-72.652, 1.902, (1.65412, 39.68)),
    (309.545, 8.777, None),
    (INF, 7.438, None),  # 13: stop
    (98.462, 1.092, (1.6779, 50.72)),
    (29.008, 0.0, None),  # 15
    (29.008, 5.718, (1.51633, 64.14)),
    (-311.324, 2.105, None),
    (252.739, 0.979, (1.67003, 47.23)),
    (22.588, 0.0, None),
    (22.588, 2.505, (1.76182, 26.52)),  # 20
    (33.442, 24.852, None),
    (72.342, 0.944, (1.70154, 41.24)),
    (24.365, 2.571, (1.72825, 28.46)),
    (42.042, 36.154, None),
    (624.538, 6.081, (1.85026, 32.27)),  # 25
    (-45.882, 1.142, (1.8081, 22.76)),
    (-117.152, 26.613623, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9395520B2/example-5")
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
