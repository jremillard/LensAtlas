"""US11467385B2/example-3: camera lens, 15 elements, 87.55 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 87.55 / 2.92
HALF_FIELD = 13.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (114.017, 4.02, (1.83481, 42.7)),  # 1
    (-129.357, 1.22, None),
    (41.49, 4.73, (1.43875, 94.9)),
    (-152.883, 0.63, None),
    (-91.942, 0.7, (1.963, 24.1)),  # 5
    (120.327, 0.19, None),
    (33.297, 4.0, (1.43875, 94.9)),
    (-220.67, 0.26, None),
    (-1358.413, 0.98, (1.755, 52.3)),
    (23.285, 3.61, None),  # 10
    (-227.223, 0.99, (1.6393, 44.9)),
    (23.18, 3.58, (1.85896, 22.7)),
    (106.679, 13.83, None),
    (INF, 0.48, None),
    (INF, 25.22, None),  # 15: stop
    (75.913, 5.01, (1.497, 81.5)),
    (-49.042, 0.04, None),
    (44.446, 6.98, (1.497, 81.5)),
    (-38.982, 1.6, (1.62004, 36.3)),
    (-169.95, 7.91, None),  # 20
    (111.697, 2.72, (1.755, 52.3)),
    (23.318, 3.03, None),
    (32.386, 6.14, (2.001, 29.1)),
    (125.586, 1.3, (1.8081, 22.8)),
    (34.64, 7.32, None),  # 25
    (-25.35, 1.2, (1.59282, 68.6)),
    (-266.543, 0.51, None),
    (51.36, 8.18, (1.497, 81.5)),
    (-75.306, 25.12, None),
    (INF, 1.5, (1.51633, 64.1)),  # 30
    (INF, 0.37, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-3")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
