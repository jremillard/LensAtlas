"""US11287620B2/table-25: camera lens, 25 elements, 72.08 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 72.08 / 2.9
HALF_FIELD = 16.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (218.592, 2.7, (1.85478, 24.8)),  # 1
    (125.729, 10.64, (1.497, 81.6)),
    (-278.494, 0.2, None),
    (88.406, 6.7, (1.53775, 74.7)),
    (254.754, 1.2, None),  # 5
    (89.588, 2.07, (1.738, 32.3)),
    (48.571, 1.3, None),
    (52.655, 8.97, (1.618, 63.4)),
    (-312547.76, 2.0, None),
    (-425.796, 1.37, (1.76385, 48.5)),  # 10
    (33.583, 3.9, (1.84666, 23.8)),
    (56.336, 16.03, None),
    (-118.862, 1.33, (1.741, 52.7)),
    (123.46, 4.5, None),
    (-63.716, 1.43, (1.72916, 54.1)),  # 15
    (79.097, 5.96, (1.85478, 24.8)),
    (-159.183, 38.29, None),
    (INF, 2.5, None),  # 18: stop
    (-2372.949, 4.41, (1.90043, 37.4)),
    (-83.332, 0.2, None),  # 20
    (91.261, 9.32, (1.497, 81.6)),
    (-47.098, 1.63, (2.001, 29.1)),
    (-258.484, 18.843, None),
    (72.775, 5.38, (1.90043, 37.4)),
    (-1116.604, 0.2, None),  # 25
    (2238.885, 1.22, (1.91082, 35.2)),
    (52.682, 8.59, (1.497, 81.6)),
    (-88.227, 3.003, None),
    (44.376, 7.9, (1.497, 81.6)),
    (-80.836, 1.26, (1.8044, 39.6)),  # 30
    (54.6, 3.546, None),
    (85.944, 4.3, (1.90366, 31.3)),
    (-124.309, 1.8, None),
    (100.024, 4.98, (1.84666, 23.8)),
    (-89.303, 0.543, None),  # 35
    (-76.657, 1.15, (1.72, 50.2)),
    (27.2, 6.5, None),
    (-45.0, 1.13, (1.6516, 58.5)),
    (-88.138, 4.223, None),
    (84.857, 5.07, (1.70154, 41.2)),  # 40
    (-166.669, 2.0, None),
    (-900.972, 8.46, (1.6516, 58.5)),
    (-26.886, 1.32, (2.001, 29.1)),
    (-448.101, 29.621, None),
    (INF, 1.5, (1.5168, 64.2)),  # 45
    (INF, 0.999351, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-25")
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
# From surface 44, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[43:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
