"""US12405455B2/example-3: camera lens, 25 elements, 8 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30
EPD = 8 / 1.9
HALF_FIELD = 34.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (-171.783, 2.3, (1.801, 35)),  # 1
    (360.342, 3.32, None),
    (2449.824, 2.3, (1.801, 35)),
    (93.547, 17.69, (1.497, 81.5)),
    (-127.73, 0.4, None),  # 5
    (164.755, 8.9, (1.43387, 95.1)),
    (-323.842, 6.9, None),
    (119.088, 10.53, (1.618, 63.3)),
    (-260.35, 0.15, None),
    (65.966, 5.53, (1.7725, 49.6)),  # 10
    (113.238, 0.83, None),
    (108.681, 2.33, (1.7725, 49.6)),
    (149.799, 0.8, None),
    (67.372, 0.9, (1.883, 40.8)),
    (14.158, 6.41, None),  # 15
    (-64.571, 7.14, (1.8081, 22.8)),
    (-13.488, 0.7, (1.883, 40.8)),
    (76.051, 0.2, None),
    (26.817, 2.89, (1.6668, 33)),
    (63.291, 54.59, None),  # 20
    (-43.87, 0.75, (1.7725, 49.6)),
    (30.844, 3.77, (1.69895, 30.1)),
    (-80.916, 2.22, None),
    (-28.353, 0.75, (1.7725, 49.6)),
    (-60.179, 6.51, None),  # 25
    (-122.743, 3.62, (1.63854, 55.4)),
    (-33.339, 0.15, None),
    (-178.655, 2.66, (1.51633, 64.1)),
    (-58.384, 0.99, None),
    (INF, 1.3, None),  # 30: stop
    (84.875, 6.24, (1.51742, 52.4)),
    (-30.166, 0.9, (1.83481, 42.7)),
    (-88.784, 32.4, None),
    (82.335, 5.14, (1.497, 81.5)),
    (-52.958, 9.14, None),  # 35
    (-451.214, 1.4, (1.83403, 37.2)),
    (24.017, 5.09, (1.48749, 70.2)),
    (137.787, 0.36, None),
    (64.625, 7.1, (1.50127, 56.5)),
    (-22.356, 1.4, (1.83481, 42.7)),  # 40
    (-69.828, 3.34, None),
    (71.892, 5.2, (1.48749, 70.2)),
    (-44.146, 0.5, None),
    (-86.855, 2.1, (1.497, 81.5)),
    (-64.323, 4.0, None),  # 45
    (INF, 33.0, (1.60859, 46.4)),
    (INF, 13.2, (1.51633, 64.1)),
    (INF, 7.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12405455B2/example-3")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
