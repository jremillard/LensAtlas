"""US8587877B2/table-7: camera lens, 10 elements, 7.85 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 7.85 / 2.95
HALF_FIELD = 44.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.254, 1.7, (1.6968, 55.5)),  # 1
    (14.299, 7.18, None),
    (142.5, 1.5, (1.6968, 55.5)),
    (11.257, 6.27, None),
    (-47.621, 2.9, (1.80518, 25.5)),  # 5
    (-19.391, 0.56, None),
    (-17.239, 0.8, (1.497, 81.6)),
    (750.0, 3.06, None),
    (14.505, 2.2, (1.8061, 33.3)),
    (52.423, 4.608, None),  # 10
    (INF, 2.402, None),  # 11: stop
    (-86.523, 1.6, (1.7725, 49.6)),
    (-16.697, 0.23, None),
    (-16.036, 3.0, (1.58913, 61.3)),
    (-6.087, 1.82, (1.84666, 23.8)),  # 15
    (-14.719, 4.513, None),
    (500.0, 2.8, (1.618, 63.4)),
    (-24.06, 2.105, None),
    (106.24, 2.4, (1.5168, 64.2)),
    (-106.24, 16.168987, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587877B2/table-7")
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
