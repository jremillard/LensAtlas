"""US8405906B2/table-5: camera lens, 19 elements, 71.4 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 71.4 / 2.9
HALF_FIELD = 17.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (213.2625, 2.0, (1.85026, 32.35)),  # 1
    (83.9093, 10.0, (1.49782, 82.52)),
    (1658.5174, 0.1, None),
    (104.1537, 8.5, (1.49782, 82.52)),
    (-20142.024, 0.1, None),  # 5
    (84.2773, 7.5, (1.603001, 65.46)),
    (817.7984, 2.0, None),
    (313.9238, 2.2, (1.834807, 42.72)),
    (33.5757, 7.661, None),
    (-75.7612, 2.0, (1.48749, 70.41)),  # 10
    (40.6855, 6.0, (1.84666, 23.78)),
    (390.5792, 4.407, None),
    (-46.5395, 2.2, (1.62299, 58.22)),
    (-158.044, 31.317, None),
    (-2307.6586, 4.5, (1.76684, 46.8)),  # 15
    (-104.6037, 0.1, None),
    (151.1718, 7.5, (1.49782, 82.52)),
    (-57.3586, 2.0, (1.834, 37.16)),
    (-129.0561, 21.434, None),
    (INF, 1.0, None),  # 20: stop
    (60.0, 2.0, (1.72825, 28.46)),
    (28.8113, 9.0, (1.71995, 50.23)),
    (233.9935, 29.871, None),
    (-1052.9199, 5.0, (1.84666, 23.78)),
    (-31.3846, 2.0, (1.800999, 34.96)),  # 25
    (57.3306, 5.246, None),
    (154.0318, 2.0, (1.834807, 42.72)),
    (43.026, 8.0, (1.49782, 82.52)),
    (-84.8918, 0.1, None),
    (41.1435, 8.0, (1.49782, 82.52)),  # 30
    (-345.8327, 10.0, None),
    (-46.4776, 2.0, (1.79952, 42.24)),
    (-74.9722, 53.464932, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405906B2/table-5")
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
