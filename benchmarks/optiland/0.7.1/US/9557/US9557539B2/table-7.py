"""US9557539B2/table-7: camera lens, 10 elements, 20 mm, f/2.8. Optiland 0.7.1.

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
    (49.997, 1.0, (1.48749, 70.2)),  # 1
    (11.79, 4.904, None),
    (19.484, 3.061, (1.741, 52.7)),
    (-34.537, 0.103, None),
    (13.653, 2.027, (1.816, 46.6)),  # 5
    (18.584, 1.711, None),
    (-54.876, 1.0, (1.6131, 44.4)),
    (9.175, 2.976, None),
    (-8.572, 1.0, (1.6131, 44.4)),
    (32.812, 2.821, (1.497, 81.6)),  # 10
    (-12.593, 0.153, None),
    (84.638, 2.688, (1.435, 95)),
    (-13.078, 0.1, None),
    (36.61, 2.533, (1.43875, 95)),
    (-21.582, 1.8, None),  # 15
    (INF, 2.209, None),  # 16: stop
    (45.603, 1.395, (1.65412, 39.7)),
    (16.441, 1.385, None),
    (22.314, 2.09, (1.7725, 49.6)),
    (156.779, 13.795, None),  # 20
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 1.000996, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557539B2/table-7")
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
