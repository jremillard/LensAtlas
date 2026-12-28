"""US11467385B2/example-4: camera lens, 20 elements, 97.07 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 97.07 / 2.92
HALF_FIELD = 12.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.79, 5.74, (1.91082, 35.3)),  # 1
    (-307.571, 1.62, (1.53775, 74.7)),
    (38.33, 1.9, None),
    (53.851, 7.31, (1.43875, 94.9)),
    (-93.659, 0.07, None),  # 5
    (59.55, 7.1, (1.43875, 94.9)),
    (-44.235, 0.95, (2.00069, 25.5)),
    (-164.661, 0.1, None),
    (43.409, 4.59, (1.497, 81.5)),
    (-86.408, 0.12, None),  # 10
    (-122.734, 0.97, (1.8515, 40.8)),
    (26.875, 3.96, None),
    (-59.975, 0.92, (1.6968, 55.5)),
    (28.933, 3.57, (1.85896, 22.7)),
    (229.535, 20.83, None),  # 15
    (INF, 0.37, None),
    (INF, 0.88, None),  # 17: stop
    (5369.938, 3.54, (1.59282, 68.6)),
    (-56.682, 33.88, None),
    (87.558, 4.96, (1.43875, 94.9)),  # 20
    (-53.346, -0.05, None),
    (40.433, 6.61, (1.43875, 94.9)),
    (-47.075, 1.19, (1.738, 32.3)),
    (-111.19, 0.22, None),
    (28.369, 1.81, (1.757, 47.8)),  # 25
    (20.367, 2.87, None),
    (33.781, 4.65, (1.6727, 32.1)),
    (-887.252, 2.88, (2.00069, 25.5)),
    (40.642, 3.91, None),
    (-48.362, 6.01, (2.00069, 25.5)),  # 30
    (-34.69, 2.5, (1.51823, 58.9)),
    (-172.798, 8.5, None),
    (-38.708, 1.33, (1.72916, 54.7)),
    (73.913, 0.18, None),
    (46.44, 5.51, (1.85478, 24.8)),  # 35
    (320.7, 25.0, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.38, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-4")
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
