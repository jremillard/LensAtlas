"""US8873160B2/example-4: telephoto lens, 13 elements, 53.78 mm, f/2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 53.78 / 2.98
HALF_FIELD = 11.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (-246.883, 4.5, (1.64481, 58.09)),  # 1
    (-37.38, 0.1, None),
    (91.646, 3.59, (1.61028, 36.6)),
    (-88.866, 1.3, None),
    (-33.24, 1.6, (1.88229, 40.23)),  # 5
    (-147.073, 0.1, None),
    (35.024, 4.06, (1.48802, 70.2)),
    (-66.541, 3.88, None),
    (-36.257, 1.2, (1.74337, 52.85)),
    (22.083, 3.02, None),  # 10
    (-23.196, 1.2, (1.64503, 33.33)),
    (24.38, 3.07, (1.86047, 37.55)),
    (-24.723, 8.12, None),
    (INF, 6.07, None),  # 14: stop
    (79.949, 2.96, (1.54697, 64.26)),  # 15
    (-68.497, 0.1, None),
    (45.502, 4.0, (1.69132, 56.07)),
    (-18.417, 1.2, (1.85542, 26.55)),
    (-48.342, 0.1, None),
    (45.054, 1.2, (1.60101, 60.46)),  # 20
    (14.197, 26.85, None),
    (-36.412, 1.2, (1.50083, 62.79)),
    (40.0, 4.5, (1.883, 40.77)),
    (-37.873, 14.92, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-4")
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
