"""US11287620B2/table-13: camera lens, 19 elements, 72.08 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 72.08 / 4.6
HALF_FIELD = 17.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (95.549, 5.4, (1.48749, 70.2)),  # 1
    (INF, 0.2, None),
    (93.98, 1.95, (1.834, 37.2)),
    (54.009, 8.1, (1.497, 81.6)),
    (538.374, 2.95, None),  # 5
    (71.512, 5.59, (1.51823, 59)),
    (-98.08, 1.38, (1.95375, 32.3)),
    (-194.492, 2.0, None),
    (-230.444, 1.0, (1.755, 52.3)),
    (27.962, 1.4, None),  # 10
    (26.42, 2.4, (1.84666, 23.8)),
    (41.166, 12.183, None),
    (-67.46, 1.0, (1.788, 47.4)),
    (38.494, 2.9, (1.85478, 24.8)),
    (427.561, 2.0, None),  # 15
    (-83.084, 1.0, (1.83481, 42.7)),
    (873.197, 26.445, None),
    (INF, 2.0, None),  # 18: stop
    (127.859, 2.93, (1.804, 46.5)),
    (-88.194, 0.2, None),  # 20
    (51.974, 5.17, (1.497, 81.6)),
    (-44.897, 1.2, (1.90366, 31.3)),
    (-162.261, 20.007, None),
    (81.995, 1.2, (2.001, 29.1)),
    (35.316, 5.0, (1.48749, 70.2)),  # 25
    (-133.881, 0.2, None),
    (52.803, 2.0, (1.90043, 37.4)),
    (336.536, 5.0, None),
    (111.476, 1.0, (1.66672, 48.3)),
    (30.261, 27.189, None),  # 30
    (-37.239, 1.2, (1.48749, 70.2)),
    (70.193, 5.55, (1.762, 40.1)),
    (-87.277, 33.975, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.999635, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-13")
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
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
