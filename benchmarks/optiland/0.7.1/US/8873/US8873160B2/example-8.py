"""US8873160B2/example-8: telephoto lens, 13 elements, 69.07 mm, f/2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 69.07 / 2.96
HALF_FIELD = 8.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (170.733, 4.5, (1.67906, 56.56)),  # 1
    (-62.309, 0.1, None),
    (55.992, 3.59, (1.66652, 57.09)),
    (-408.165, 1.3, None),
    (-63.993, 1.6, (1.84666, 23.78)),  # 5
    (230.919, 0.1, None),
    (36.352, 4.06, (1.48988, 69.97)),
    (-129.94, 4.85, None),
    (-176.369, 1.2, (1.71614, 55.14)),
    (21.573, 3.02, None),  # 10
    (-24.019, 1.2, (1.67309, 37.73)),
    (33.646, 3.07, (1.83539, 24.07)),
    (-41.833, 15.66, None),
    (INF, 8.0, None),  # 14: stop
    (741.056, 2.96, (1.67772, 56.62)),  # 15
    (-34.053, 0.1, None),
    (69.172, 4.0, (1.60197, 60.4)),
    (-21.967, 1.2, (1.84666, 23.78)),
    (-60.245, 0.1, None),
    (78.301, 1.2, (1.729, 54.7)),  # 20
    (33.209, 17.64, None),
    (-50.168, 1.2, (1.54095, 64.77)),
    (19.947, 3.2, (1.70647, 43.25)),
    (12954.948, 16.74, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-8")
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
