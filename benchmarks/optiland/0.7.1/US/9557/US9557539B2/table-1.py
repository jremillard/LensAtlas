"""US9557539B2/table-1: camera lens, 10 elements, 18 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 18 / 2.8
HALF_FIELD = 15.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.279, 1.0, (1.497, 81.6)),  # 1
    (12.089, 5.404, None),
    (19.009, 3.287, (1.72916, 54.7)),
    (-34.417, 0.1, None),
    (13.573, 2.073, (1.816, 46.6)),  # 5
    (19.915, 1.786, None),
    (-52.24, 1.0, (1.6134, 44.3)),
    (8.724, 3.221, None),
    (-8.863, 1.0, (1.6134, 44.3)),
    (24.506, 2.789, (1.497, 81.6)),  # 10
    (-13.22, 0.1, None),
    (60.224, 2.568, (1.43875, 95)),
    (-13.295, 0.1, None),
    (32.652, 2.485, (1.43875, 95)),
    (-21.88, 1.8, None),  # 15
    (INF, 2.2, None),  # 16: stop
    (51.961, 1.0, (1.65412, 39.7)),
    (15.785, 0.859, None),
    (19.813, 2.618, (1.7725, 49.6)),
    (348.818, 13.259, None),  # 20
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 1.000865, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557539B2/table-1")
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
