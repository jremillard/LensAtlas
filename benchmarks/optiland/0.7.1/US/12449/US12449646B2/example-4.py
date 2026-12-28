"""US12449646B2/example-4: telephoto lens, 17 elements, 130.95 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 130.95 / 1.86
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.715, 6.98, (1.84666, 23.8)),  # 1
    (245.193, 0.35, None),
    (62.217, 9.16, (1.497, 81.5)),
    (223.597, 0.55, None),
    (56.551, 10.42, (1.497, 81.5)),  # 5
    (799.841, 3.59, (1.77047, 29.7)),
    (33.661, 1.89, None),
    (40.413, 10.28, (1.497, 81.5)),
    (-185.049, 1.9, (1.77047, 29.7)),
    (798.092, 3.38, None),  # 10
    (INF, 2.45, None),  # 11: stop
    (INF, 1.35, (1.618, 63.4)),
    (38.615, 24.03, None),
    (157.599, 1.25, (1.92286, 20.9)),
    (47.803, 4.6, (1.804, 46.5)),  # 15
    (-142.411, 1.8, None),
    (-295.214, 2.08, (1.92286, 20.9)),
    (-73.431, 0.97, None),
    (-88.195, 1.0, (1.91082, 35.3)),
    (54.928, 3.89, None),  # 20
    (40.006, 9.01, (1.60311, 60.6)),
    (-50.592, 1.5, (1.84666, 23.8)),
    (797.299, 4.02, None),
    (197.831, 6.5, (2.00069, 25.5)),
    (-52.908, 1.5, None),  # 25
    (-59.824, 1.6, (1.65844, 50.9)),
    (31.679, 7.95, (1.80518, 25.5)),
    (207.181, 8.55, None),
    (-28.564, 1.6, (1.58913, 61.1)),
    (-50.386, 12.63, None),  # 30
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12449646B2/example-4")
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
