"""US8873160B2/example-2: telephoto lens, 13 elements, 75.91 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 75.91 / 3.25
HALF_FIELD = 8.345

ROWS = [  # radius, thickness, (index, Abbe number)
    (8316.838, 4.5, (1.65231, 32.49)),  # 1
    (-45.159, 0.1, None),
    (59.876, 3.59, (1.62974, 58.85)),
    (-301.934, 1.3, None),
    (-47.65, 1.6, (1.87324, 34.37)),  # 5
    (-1908.805, 0.1, None),
    (25.401, 4.06, (1.49179, 69.74)),
    (295.878, 4.81, None),
    (-2492.55, 1.2, (1.7154, 48.47)),
    (16.137, 3.02, None),  # 10
    (-52.153, 1.2, (1.64041, 33.48)),
    (16.24, 3.07, (1.86343, 34.31)),
    (-69.922, 6.09, None),
    (INF, 8.0, None),  # 14: stop
    (80.673, 2.96, (1.50793, 67.92)),  # 15
    (-57.818, 0.1, None),
    (44.229, 4.0, (1.69458, 55.94)),
    (-19.099, 1.2, (1.85141, 25.2)),
    (-52.733, 0.1, None),
    (54.807, 1.2, (1.83657, 43.81)),  # 20
    (15.108, 25.52, None),
    (-28.418, 1.2, (1.488, 70.2)),
    (40.0, 4.5, (1.86821, 31.76)),
    (-34.056, 17.15, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-2")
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
