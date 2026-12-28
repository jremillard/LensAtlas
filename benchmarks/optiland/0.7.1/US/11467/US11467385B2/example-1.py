"""US11467385B2/example-1: camera lens, 20 elements, 99.7 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 99.7 / 2.92
HALF_FIELD = 12.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (115.041, 4.96, (2.00069, 25.5)),  # 1
    (-298.226, 1.2, (1.53172, 48.8)),
    (40.529, 3.2, None),
    (76.747, 6.59, (1.59522, 67.7)),
    (-118.732, 0.15, None),  # 5
    (130.015, 7.45, (1.60311, 60.6)),
    (-46.212, 1.2, (2.00069, 25.5)),
    (-374.729, 0.2, None),
    (39.827, 6.48, (1.497, 81.5)),
    (-98.026, 1.0, None),  # 10
    (-142.559, 1.2, (1.83481, 42.7)),
    (33.718, 3.8, None),
    (-73.427, 1.2, (1.7432, 49.3)),
    (33.507, 4.63, (1.8081, 22.8)),
    (INF, 21.24, None),  # 15
    (INF, 0.2, None),
    (INF, 1.11, None),  # 17: stop
    (328.213, 3.59, (1.61997, 63.9)),
    (-59.848, 22.07, None),
    (69.543, 4.29, (1.59522, 67.7)),  # 20
    (-76.731, 0.2, None),
    (61.23, 5.38, (1.603, 65.4)),
    (-38.999, 2.0, (1.76182, 26.5)),
    (-310.133, 1.0, None),
    (633.353, 1.2, (1.801, 35)),  # 25
    (27.848, 2.84, None),
    (35.158, 1.38, (1.48749, 70.2)),
    (40.315, 2.85, (1.48749, 70.2)),
    (165.151, 6.6, None),
    (-103.219, 4.57, (1.8081, 22.8)),  # 30
    (-24.96, 1.2, (1.48749, 70.2)),
    (44.976, 8.95, None),
    (-21.059, 1.2, (1.618, 63.3)),
    (-56.682, 0.2, None),
    (58.438, 4.39, (1.60311, 60.6)),  # 35
    (-447.212, 23.38, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.37, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-1")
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
