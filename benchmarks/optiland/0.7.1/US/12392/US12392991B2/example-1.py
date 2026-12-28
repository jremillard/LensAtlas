"""US12392991B2/example-1: camera lens, 15 elements, 85.4 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 85.4 / 1.85
HALF_FIELD = 14.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.092, 5.36, (1.92286, 20.9)),  # 1
    (198.248, 3.02, None),
    (35.481, 5.48, (1.59522, 67.7)),
    (82.774, 0.6, None),
    (107.37, 1.8, (1.84666, 23.8)),  # 5
    (27.867, 3.28, None),
    (35.143, 8.0, (1.59522, 67.7)),
    (-96.723, 1.5, (1.85478, 24.8)),
    (5640.333, 2.02, None),
    (INF, 2.0, None),  # 10: stop
    (-698.314, 1.0, (1.60311, 60.6)),
    (31.166, 9.49, None),
    (83.514, 1.1, (1.84666, 23.8)),
    (24.973, 5.36, (1.804, 46.5)),
    (-1796.766, 2.0, None),  # 15
    (-262.626, 2.91, (1.8081, 22.8)),
    (-41.46, 1.0, (1.62588, 35.7)),
    (58.693, 1.1, None),
    (157.2, 1.25, (1.84666, 23.8)),
    (74.459, 3.64, None),  # 20
    (32.506, 9.6, (1.56384, 60.7)),
    (-53.118, 9.28, None),
    (-46.134, 1.35, (1.83481, 42.7)),
    (64.875, 0.2, None),
    (55.064, 7.72, (2.00069, 25.5)),  # 25
    (-52.596, 4.45, None),
    (-25.396, 1.6, (1.58913, 61.1)),
    (-105.676, 12.0, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.4, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392991B2/example-1")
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
