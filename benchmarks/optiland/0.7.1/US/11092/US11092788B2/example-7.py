"""US11092788B2/example-7: camera lens, 11 elements, 16.127 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 16.127 / 1.84
HALF_FIELD = 30.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.97293, 1.0, (2.001, 29.13)),  # 1
    (14.02973, 3.905, None),
    (-148.00786, 1.0, (1.92286, 18.9)),
    (24.08655, 2.651, None),
    (-68.5957, 1.0, (1.90366, 31.31)),  # 5
    (44.52832, 4.479, (1.95906, 17.47)),
    (-51.91903, 0.2, None),
    (30.32147, 4.5, (1.883, 40.76)),
    (-42.27466, 12.499, None),
    (INF, 5.505, None),  # 10
    (-11.38487, 1.0, (1.7552, 27.51)),  # 11: stop
    (-312.6968, 1.122, None),
    (-29.29837, 3.0, (1.755, 52.32)),
    (-17.66877, 0.5, None),
    (327.34593, 3.975, (1.71299, 53.87)),  # 15
    (-20.35729, 0.2, None),
    (65.83732, 0.8, (1.90525, 35.04)),
    (20.26902, 4.96, (1.497, 81.54)),
    (-57.19295, 0.3, None),
    (27.01366, 3.0, (1.6968, 55.53)),  # 20
    (120.28671, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.571, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092788B2/example-7")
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
