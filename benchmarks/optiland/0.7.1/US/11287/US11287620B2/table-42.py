"""US11287620B2/table-42: camera lens, 20 elements, 72.08 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 72.08 / 4.5
HALF_FIELD = 16.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.809, 4.9, (1.51823, 59)),  # 1
    (INF, 0.2, None),
    (120.285, 1.95, (1.65412, 39.7)),
    (52.0, 7.5, (1.43875, 95)),
    (654.604, 2.95, None),  # 5
    (67.375, 1.38, (1.8919, 37.1)),
    (33.851, 7.0, (1.6968, 55.5)),
    (-497.901, 2.0, None),
    (-200.377, 1.0, (1.804, 46.5)),
    (26.188, 1.4, None),  # 10
    (26.808, 2.4, (1.84666, 23.8)),
    (50.0, 16.46, None),
    (-97.764, 1.0, (1.72916, 54.1)),
    (38.712, 2.9, (1.85478, 24.8)),
    (207.147, 2.0, None),  # 15
    (-60.093, 1.0, (1.7725, 49.6)),
    (-36895.611, 27.294, None),
    (INF, 2.0, None),  # 18: stop
    (96.048, 2.43, (1.804, 46.5)),
    (-128.585, 0.2, None),  # 20
    (47.142, 5.17, (1.53775, 74.7)),
    (-58.053, 1.2, (2.001, 29.1)),
    (-309.281, 18.502, None),
    (79.885, 1.2, (2.001, 29.1)),
    (30.245, 4.4, (1.497, 81.6)),  # 25
    (-96.418, 0.2, None),
    (47.399, 3.0, (1.83481, 42.7)),
    (154.412, 12.0, None),
    (-183.762, 2.5, (1.85478, 24.8)),
    (-27.067, 1.0, (1.804, 46.5)),  # 30
    (37.271, 7.062, None),
    (145.885, 3.4, (1.80518, 25.4)),
    (-108.356, 3.871, None),
    (-37.83, 1.2, (1.98613, 16.5)),
    (-52.287, 38.634, None),  # 35
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.998298, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-42")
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
