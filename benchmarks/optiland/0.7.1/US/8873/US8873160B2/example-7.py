"""US8873160B2/example-7: telephoto lens, 13 elements, 59.76 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 59.76 / 3.52
HALF_FIELD = 10.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (-133.266, 4.5, (1.68542, 43.61)),  # 1
    (-33.934, 0.1, None),
    (50.701, 3.59, (1.64858, 57.91)),
    (-133.433, 1.3, None),
    (-32.534, 1.6, (1.84666, 23.78)),  # 5
    (-159.283, 0.1, None),
    (33.63, 4.06, (1.488, 70.2)),
    (-43.171, 0.46, None),
    (-32.752, 1.2, (1.77033, 49.87)),
    (19.603, 3.02, None),  # 10
    (-23.392, 1.2, (1.65686, 46.71)),
    (19.637, 3.07, (1.85035, 31.61)),
    (-26.582, 8.11, None),
    (INF, 3.33, None),  # 14: stop
    (318.449, 2.96, (1.488, 70.2)),  # 15
    (-35.608, 0.1, None),
    (-1399.57, 4.0, (1.68119, 56.47)),
    (-14.673, 1.2, (1.84667, 23.78)),
    (-30.191, 1.33, None),
    (25.206, 1.2, (1.48802, 70.2)),  # 20
    (13.335, 30.91, None),
    (-32.526, 1.2, (1.62882, 58.89)),
    (62.237, 4.5, (1.5559, 44.92)),
    (-19.977, 17.54, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-7")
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
