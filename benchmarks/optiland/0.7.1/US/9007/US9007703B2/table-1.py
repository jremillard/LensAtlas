"""US9007703B2/table-1: camera lens, 9 elements, 40 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 40 / 2.89
HALF_FIELD = 20.479

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.6938, 3.5, (1.743997, 44.79)),  # 1
    (-216.223, 1.5, (1.51633, 64.14)),
    (13.129, 12.5, None),
    (34.1159, 6.1, (1.699998, 48.08)),
    (-14.9811, 1.5, (1.581439, 40.75)),  # 5
    (265.8581, 2.5, None),
    (INF, 7.2, None),  # 7: stop
    (-33.7748, 1.4, (1.740769, 27.79)),
    (41.5423, 1.7, None),
    (-60.0662, 3.3, (1.651597, 58.55)),  # 10
    (-26.1423, 0.2, None),
    (54.7001, 3.9, (1.740999, 52.64)),
    (-34.9008, 1.2, None),
    (229.2568, 1.6, (1.772499, 49.6)),
    (37.7106, 1.0, None),  # 15
    (70.8279, 3.6, (1.548141, 45.78)),
    (-91.4184, 39.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9007703B2/table-1")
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
