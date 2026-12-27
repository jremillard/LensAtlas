"""US11287620B2/table-21: camera lens, 25 elements, 72.08 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25
EPD = 72.08 / 2.9
HALF_FIELD = 16.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (211.989, 2.71, (1.85478, 24.8)),  # 1
    (99.937, 0.98, None),
    (119.824, 7.8, (1.497, 81.6)),
    (-1695.428, 0.2, None),
    (87.128, 8.6, (1.72916, 54.1)),  # 5
    (1485.614, 1.2, None),
    (74.974, 2.07, (1.738, 32.3)),
    (47.595, 2.41, None),
    (64.981, 8.7, (1.61997, 63.9)),
    (595.83, 2.0, None),  # 10
    (-839.107, 1.5, (1.788, 47.4)),
    (34.909, 2.0, None),
    (35.588, 3.5, (1.8081, 22.8)),
    (63.361, 16.7, None),
    (-95.248, 1.32, (1.804, 46.6)),  # 15
    (111.987, 4.5, None),
    (-64.408, 1.37, (1.618, 63.4)),
    (149.839, 4.6, (2.0509, 26.9)),
    (-157.19, 40.743, None),
    (301.713, 3.08, (1.90043, 37.4)),  # 20
    (-250.285, 0.2, None),
    (-565.98, 7.16, (1.497, 81.6)),
    (-46.079, 1.53, (2.001, 29.1)),
    (-75.606, 9.075, None),
    (INF, 2.4, None),  # 25: stop
    (81.83, 1.51, (1.90366, 31.3)),
    (40.84, 7.5, (1.497, 81.6)),
    (-459.366, 0.5, None),
    (43.465, 4.6, (1.85025, 30)),
    (81.416, 3.62, None),  # 30
    (76.442, 5.8, (1.5941, 60.5)),
    (173.707, 1.39, (1.90366, 31.3)),
    (53.463, 5.99, None),
    (73.105, 5.24, (1.755, 52.3)),
    (-158.062, 1.8, None),  # 35
    (258.881, 4.0, (1.84666, 23.8)),
    (-114.093, 1.23, (1.61405, 55)),
    (31.643, 6.5, None),
    (-59.612, 1.14, (1.50137, 56.4)),
    (-1064.653, 3.6, None),  # 40
    (91.538, 4.96, (1.67003, 47.3)),
    (-118.728, 1.58, None),
    (-311.03, 6.88, (1.6485, 53)),
    (-26.359, 1.24, (2.001, 29.1)),
    (-91.199, 50.757, None),  # 45
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 0.998234, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287620B2/table-21")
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
# From surface 45, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[44:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
