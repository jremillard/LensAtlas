"""US11467385B2/example-2: telephoto lens, 20 elements, 111.55 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 111.55 / 2.92
HALF_FIELD = 10.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (85.29, 5.22, (1.9165, 31.6)),  # 1
    (-257.004, 2.93, (1.57135, 53)),
    (38.839, 1.99, None),
    (57.219, 6.93, (1.43875, 94.9)),
    (-99.117, 0.1, None),  # 5
    (90.064, 6.53, (1.53775, 74.7)),
    (-49.382, 0.97, (2.001, 29.1)),
    (-279.109, 0.1, None),
    (36.255, 6.06, (1.43875, 94.9)),
    (-103.644, 0.1, None),  # 10
    (-201.431, 0.95, (1.816, 46.6)),
    (30.483, 4.64, None),
    (-93.27, 0.97, (1.59282, 68.6)),
    (32.887, 4.07, (1.78472, 25.7)),
    (227.24, 18.64, None),  # 15
    (INF, 0.47, None),
    (INF, 10.24, None),  # 17: stop
    (686.622, 4.34, (1.53775, 74.7)),
    (-53.732, 17.27, None),
    (62.211, 4.29, (1.43875, 94.9)),  # 20
    (-76.198, 0.07, None),
    (93.757, 4.03, (1.53775, 74.7)),
    (-45.927, 1.82, (1.7552, 27.5)),
    (-153.709, 1.12, None),
    (311.541, 4.4, (1.8061, 33.3)),  # 25
    (32.686, 1.36, None),
    (35.676, 2.98, (1.64, 60.1)),
    (43.556, 5.0, (1.95906, 17.5)),
    (50.034, 4.71, None),
    (-1008.598, 5.03, (1.64769, 33.8)),  # 30
    (-22.613, 2.0, (1.51633, 64.1)),
    (57.92, 9.8, None),
    (-20.232, 1.68, (1.53775, 74.7)),
    (-105.272, 0.2, None),
    (68.348, 5.72, (1.755, 52.3)),  # 35
    (-260.009, 22.0, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.36, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-2")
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
# From surface 36, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[35:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
