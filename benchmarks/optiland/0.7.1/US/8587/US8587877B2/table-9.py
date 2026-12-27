"""US8587877B2/table-9: camera lens, 9 elements, 7.592 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 7.592 / 3.61
HALF_FIELD = 44.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.082, 2.0, (1.60311, 60.7)),  # 1
    (16.284, 7.932, None),
    (100.849, 2.0, (1.6968, 55.5)),
    (10.253, 9.105, None),
    (18.23, 3.5, (1.71736, 29.5)),  # 5
    (-32.781, 0.5, None),
    (-46.143, 1.0, (1.8061, 40.7)),
    (8.795, 1.0, None),
    (12.807, 3.4, (1.71736, 29.5)),
    (311.93, 3.715, None),  # 10
    (INF, 2.454, None),  # 11: stop
    (-58.765, 3.4, (1.7725, 49.6)),
    (-12.403, 0.2, None),
    (INF, 4.0, (1.58913, 61.3)),
    (-8.78, 2.3, (1.84666, 23.8)),  # 15
    (-31.509, 6.246, None),
    (INF, 2.952, (1.618, 63.4)),
    (-24.646, 17.510061, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587877B2/table-9")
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
