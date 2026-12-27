"""US11092788B2/example-2: camera lens, 11 elements, 12.371 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 12.371 / 1.85
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.41445, 2.42, (2.001, 29.13)),  # 1
    (10.76445, 5.34, None),
    (INF, 1.17, (1.6228, 56.91)),
    (16.39544, 4.23, None),
    (INF, 6.22, (1.72825, 28.31)),  # 5
    (-26.19033, 0.2, None),
    (42.58435, 3.82, (1.92287, 18.9)),
    (INF, 1.35, None),
    (-35.83706, 1.91, (1.90366, 31.42)),
    (33.35, 4.73, (1.713, 53.87)),  # 10
    (-17.36773, 6.6, None),
    (INF, 4.75, None),  # 12: stop
    (-14.93706, 1.23, (1.84667, 23.79)),
    (INF, 0.5, None),
    (-52.58636, 4.41, (1.83481, 42.73)),  # 15
    (-19.12775, 1.91, None),
    (87.44098, 1.08, (1.84667, 23.79)),
    (27.167, 5.08, (1.497, 81.59)),
    (-27.167, 0.36, None),
    (42.67084, 3.78, (1.85151, 40.73)),  # 20
    (-88.73563, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.26, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092788B2/example-2")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
