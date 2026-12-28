"""US9557539B2/table-11: camera lens, 10 elements, 20 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 20 / 2.8
HALF_FIELD = 14.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.438, 1.0, (1.48749, 70.2)),  # 1
    (12.873, 4.776, None),
    (19.323, 3.835, (1.741, 52.7)),
    (-39.441, 0.333, None),
    (13.958, 1.935, (1.816, 46.6)),  # 5
    (18.048, 1.749, None),
    (-48.952, 1.0, (1.6131, 44.4)),
    (9.756, 2.892, None),
    (-8.385, 1.0, (1.6131, 44.4)),
    (18.153, 2.833, (1.497, 81.6)),  # 10
    (-13.057, 0.1, None),
    (62.807, 2.824, (1.497, 81.6)),
    (-14.128, 0.1, None),
    (41.312, 2.595, (1.497, 81.6)),
    (-23.712, 1.8, None),  # 15
    (INF, 2.277, None),  # 16: stop
    (45.872, 1.14, (1.65412, 39.7)),
    (15.6, 0.92, None),
    (22.515, 2.103, (1.7725, 49.6)),
    (332.369, 13.539, None),  # 20
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 1.00091, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557539B2/table-11")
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
