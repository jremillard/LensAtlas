"""US11092788B2/example-4: camera lens, 10 elements, 16.577 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.577 / 1.83
HALF_FIELD = 29.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.73034, 1.0, (2.001, 29.13)),  # 1
    (16.15654, 3.787, None),
    (-74.11989, 1.0, (1.92286, 18.9)),
    (41.06008, 2.0, None),
    (-139.66763, 5.301, (1.95906, 17.47)),  # 5
    (-46.85745, 0.2, None),
    (31.30068, 4.5, (1.90366, 31.31)),
    (-49.17896, 12.026, None),
    (INF, 5.488, None),  # 9: stop
    (-11.36869, 1.0, (1.80518, 25.42)),  # 10
    (-447.52834, 0.994, None),
    (-29.37504, 3.0, (1.92286, 18.9)),
    (-17.7461, 0.5, None),
    (337.20842, 4.166, (1.62041, 60.29)),
    (-18.17366, 0.2, None),  # 15
    (91.60346, 0.8, (1.80809, 22.76)),
    (19.91817, 4.798, (1.497, 81.54)),
    (-75.09727, 0.3, None),
    (29.58958, 3.0, (1.7725, 49.6)),
    (217.20301, 10.0, None),  # 20
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 11.586, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092788B2/example-4")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
