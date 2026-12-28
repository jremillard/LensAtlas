"""US11287620B2/table-17: camera lens, 20 elements, 72.08 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 72.08 / 4.6
HALF_FIELD = 16.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (120.884, 5.4, (1.48749, 70.2)),  # 1
    (INF, 0.2, None),
    (109.398, 1.95, (1.738, 32.3)),
    (58.845, 8.1, (1.53775, 74.7)),
    (1249.592, 2.95, None),  # 5
    (81.455, 5.59, (1.5941, 60.5)),
    (-121.229, 1.38, (1.90366, 31.3)),
    (-288.457, 2.0, None),
    (-322.128, 1.0, (1.755, 52.3)),
    (26.652, 1.4, None),  # 10
    (25.806, 2.4, (1.84666, 23.8)),
    (42.918, 12.709, None),
    (-58.813, 1.0, (1.61997, 63.9)),
    (-296.883, 1.3, None),
    (-187.864, 1.0, (1.804, 46.5)),  # 15
    (24.516, 4.1, (1.8, 29.9)),
    (540.867, 1.5, None),
    (-70.35, 1.0, (1.883, 40.8)),
    (-1156.493, 23.262, None),
    (INF, 2.0, None),  # 20: stop
    (513.556, 2.93, (1.755, 52.3)),
    (-57.197, 0.2, None),
    (34.94, 5.17, (1.497, 81.6)),
    (-52.55, 1.2, (1.90366, 31.3)),
    (421.282, 21.661, None),  # 25
    (118.288, 1.2, (2.001, 29.1)),
    (39.474, 4.5, (1.48749, 70.2)),
    (-86.85, 0.2, None),
    (58.198, 2.5, (1.85883, 30)),
    (906.824, 5.059, None),  # 30
    (702.226, 2.2, (1.8081, 22.8)),
    (-52.353, 1.0, (1.6727, 32.1)),
    (59.484, 27.189, None),
    (-25.672, 1.2, (1.48749, 70.2)),
    (-39.726, 36.538, None),  # 35
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.99745, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-17")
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
# From surface 35, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[34:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
