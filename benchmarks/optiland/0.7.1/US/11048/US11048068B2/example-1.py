"""US11048068B2/example-1: telephoto lens, 17 elements, 588 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 588 / 4.12
HALF_FIELD = 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (273.587, 14.64, (1.53172, 48.8)),  # 1
    (-1485.165, 128.46, None),
    (117.735, 17.18, (1.437, 95.1)),
    (-340.216, 3.8, (1.738, 32.3)),
    (113.761, 0.5, None),  # 5
    (87.35, 13.2, (1.43387, 95.1)),
    (556.638, 76.31, None),
    (INF, 1.5, None),  # 8: stop
    (81.222, 13.94, (1.8081, 22.8)),
    (-94.963, 1.5, (1.90315, 29.8)),  # 10
    (67.02, 41.89, None),
    (131.816, 1.99, (1.8081, 22.8)),
    (55.592, 5.71, (1.90366, 31.3)),
    (250.974, 7.77, None),
    (69.133, 4.58, (1.85478, 24.8)),  # 15
    (-102.654, 1.62, (1.76385, 48.5)),
    (43.635, 2.75, None),
    (-106.232, 1.57, (1.91082, 35.3)),
    (154.026, 8.63, None),
    (-98.673, 3.72, (1.51633, 64.1)),  # 20
    (-35.168, 1.7, (1.59282, 68.6)),
    (-74.809, 20.26, None),
    (168.218, 7.73, (1.738, 32.3)),
    (-49.665, 1.9, (1.92286, 18.9)),
    (-94.113, 45.01, None),  # 25
    (-91.27, 2.0, (1.85025, 30.1)),
    (188.331, 2.15, None),
    (79.827, 8.02, (1.51742, 52.4)),
    (-95.869, 30.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11048068B2/example-1")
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
