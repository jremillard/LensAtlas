"""US11287620B2/table-29: camera lens, 25 elements, 72.08 mm, f/2.9. Optiland 0.7.1.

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
HALF_FIELD = 16.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (101.46, 2.7, (1.85883, 30)),  # 1
    (66.915, 13.71, (1.5941, 60.5)),
    (-1371.819, 1.2, None),
    (67.496, 4.82, (1.48749, 70.2)),
    (92.998, 0.5, None),  # 5
    (85.477, 2.07, (1.72047, 34.7)),
    (44.079, 1.3, None),
    (47.0, 10.66, (1.5941, 60.5)),
    (30296.049, 2.0, None),
    (-504.435, 1.37, (1.7725, 49.6)),  # 10
    (33.0, 4.3, (1.84666, 23.8)),
    (54.479, 17.0, None),
    (-152.165, 1.33, (1.90043, 37.4)),
    (69.197, 4.5, None),
    (-95.66, 1.43, (1.497, 81.6)),  # 15
    (61.219, 4.56, (2.0509, 26.9)),
    (794.082, 43.514, None),
    (INF, 2.5, None),  # 18: stop
    (450.007, 5.61, (1.90366, 31.3)),
    (-83.998, 0.2, None),  # 20
    (115.169, 9.32, (1.497, 81.6)),
    (-51.093, 1.63, (2.001, 29.1)),
    (-531.092, 27.812, None),
    (63.003, 5.88, (1.91082, 35.2)),
    (-1550.091, 0.2, None),  # 25
    (-6787.793, 1.22, (1.90366, 31.3)),
    (41.335, 9.69, (1.53775, 74.7)),
    (-109.863, 1.7, None),
    (38.816, 6.5, (1.497, 81.6)),
    (-94.506, 1.26, (1.90366, 31.3)),  # 30
    (41.448, 4.14, None),
    (53.883, 5.77, (1.90366, 31.3)),
    (-111.107, 1.8, None),
    (258.0, 3.6, (1.84666, 23.8)),
    (-65.396, 1.15, (1.6516, 58.5)),  # 35
    (27.068, 7.5, None),
    (-33.923, 1.13, (1.6516, 58.5)),
    (-55.833, 2.6, None),
    (96.283, 4.67, (1.7552, 27.5)),
    (-61.974, 2.0, None),  # 40
    (224.495, 5.46, (1.51633, 64.1)),
    (-30.52, 1.32, (2.001, 29.1)),
    (217.587, 29.767, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 1.002071, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-29")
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
# From surface 43, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[42:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
