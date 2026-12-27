"""US8587877B2/table-3: camera lens, 8 elements, 7.839 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 7.839 / 3.6
HALF_FIELD = 44.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.323, 2.0, (1.8042, 46.5)),  # 1
    (13.889, 6.831, None),
    (72.755, 2.0, (1.713, 53.9)),
    (8.108, 8.015, None),
    (19.814, 6.3, (1.84666, 23.8)),  # 5
    (-500.0, 1.761, None),
    (INF, 2.097, None),  # 7: stop
    (-26.81, 4.4, (1.713, 53.9)),
    (-14.932, 0.15, None),
    (61.554, 4.3, (1.618, 63.4)),  # 10
    (-7.66, 0.824, (1.84666, 23.8)),
    (-17.322, 2.564, None),
    (-18.819, 0.8, (1.84666, 23.8)),
    (-29.367, 3.958, None),
    (192.518, 3.0, (1.618, 63.4)),  # 15
    (-27.082, 15.073337, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587877B2/table-3")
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
