"""US11287620B2/table-33: camera lens, 20 elements, 72.08 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 72.08 / 4.1
HALF_FIELD = 16.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (117.757, 4.0, (1.48749, 70.2)),  # 1
    (-2773.131, 0.2, None),
    (103.049, 1.5, (1.7495, 35.3)),
    (56.571, 7.4, (1.497, 81.6)),
    (INF, 2.95, None),  # 5
    (68.207, 1.2, (1.90043, 37.4)),
    (38.0, 7.5, (1.58313, 59.4)),
    (-280.407, 2.0, None),
    (-209.874, 1.2, (1.7725, 49.6)),
    (26.762, 2.0, None),  # 10
    (27.082, 2.0, (1.84666, 23.8)),
    (45.797, 16.46, None),
    (-55.344, 1.2, (1.755, 52.3)),
    (50.834, 3.66, (1.85478, 24.8)),
    (-300.0, 1.82, None),  # 15
    (-43.73, 1.2, (1.62299, 58.2)),
    (-40130.232, 21.84, None),
    (INF, 1.0, None),  # 18: stop
    (111.055, 4.307, (1.883, 40.8)),
    (-80.378, 0.2, None),  # 20
    (41.051, 5.891, (1.48749, 70.2)),
    (-47.843, 1.2, (2.001, 29.1)),
    (-418.179, 3.821, None),
    (47.946, 5.07, (1.59282, 68.6)),
    (-92.822, 1.0, (1.90366, 31.3)),  # 25
    (37.216, 0.3, None),
    (32.262, 5.943, (1.61405, 55)),
    (-84.092, 5.0, None),
    (635.248, 3.0, (1.85025, 30)),
    (-25.936, 1.0, (1.804, 46.5)),  # 30
    (41.076, 9.946, None),
    (75.873, 3.127, (1.83481, 42.7)),
    (-194.544, 9.066, None),
    (-21.491, 1.2, (1.734, 51.5)),
    (-36.089, 45.636, None),  # 35
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 1.002888, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-33")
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
