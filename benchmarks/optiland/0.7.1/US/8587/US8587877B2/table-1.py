"""US8587877B2/table-1: camera lens, 10 elements, 7.735 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 7.735 / 3.61
HALF_FIELD = 44.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.341, 1.7, (1.8061, 40.7)),  # 1
    (14.839, 6.839, None),
    (76.145, 1.5, (1.713, 53.9)),
    (9.969, 7.965, None),
    (-25.963, 2.15, (1.80518, 25.5)),  # 5
    (-15.329, 0.509, None),
    (-13.756, 0.8, (1.618, 63.4)),
    (-45.14, 0.15, None),
    (19.039, 3.2, (1.80518, 25.5)),
    (102.845, 6.93, None),  # 10
    (INF, 1.8, None),  # 11: stop
    (-750.0, 1.78, (1.8061, 40.7)),
    (-19.93, 0.17, None),
    (-33.275, 2.9, (1.62041, 60.3)),
    (-7.039, 1.3, (1.84666, 23.8)),  # 15
    (-22.096, 4.566, None),
    (-118.519, 2.8, (1.618, 63.4)),
    (-19.73, 1.75, None),
    (97.641, 3.1, (1.497, 81.6)),
    (-97.641, 16.964657, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587877B2/table-1")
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
