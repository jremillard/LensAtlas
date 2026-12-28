"""US9557539B2/table-3: camera lens, 10 elements, 22 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 22 / 2.8
HALF_FIELD = 12.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.272, 1.0, (1.56384, 60.7)),  # 1
    (13.043, 3.631, None),
    (19.288, 3.399, (1.7725, 49.6)),
    (-41.615, 0.261, None),
    (13.95, 1.979, (1.7725, 49.6)),  # 5
    (18.983, 1.917, None),
    (-74.991, 1.0, (1.6134, 44.3)),
    (8.971, 3.21, None),
    (-8.275, 1.0, (1.6134, 44.3)),
    (32.585, 2.721, (1.497, 81.6)),  # 10
    (-12.389, 0.1, None),
    (71.065, 3.122, (1.43875, 95)),
    (-12.682, 0.1, None),
    (34.209, 3.012, (1.497, 81.6)),
    (-26.316, 1.8, None),  # 15
    (INF, 2.586, None),  # 16: stop
    (47.168, 1.662, (1.65412, 39.7)),
    (15.387, 2.712, None),
    (24.367, 1.753, (1.816, 46.6)),
    (184.031, 12.78, None),  # 20
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 1.002974, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557539B2/table-3")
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
