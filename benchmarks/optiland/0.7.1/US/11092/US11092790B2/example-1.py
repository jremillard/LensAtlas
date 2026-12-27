"""US11092790B2/example-1: camera lens, 8 elements, 24.267 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 24.267 / 1.85
HALF_FIELD = 21.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (191.20967, 0.99, (1.713, 53.87)),  # 1
    (21.78713, 2.68, None),
    (INF, 3.57, (1.84667, 23.79)),
    (-47.87325, 6.2, None),
    (16.78523, 5.1, (1.80401, 46.57)),  # 5
    (-30.357, 1.75, (1.61293, 37.01)),
    (15.55703, 5.08, None),
    (INF, 6.2, None),  # 8: stop
    (-10.42256, 2.57, (1.84667, 23.79)),
    (65.348, 4.28, (1.58913, 61.25)),  # 10
    (-14.60676, 0.19, None),
    (INF, 7.2, (1.85151, 40.73)),
    (-32.27998, 0.23, None),
    (53.50733, 8.0, (1.85151, 40.73)),
    (-100.00663, 10.0, None),  # 15
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 12.151, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092790B2/example-1")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
