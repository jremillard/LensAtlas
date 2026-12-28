"""US8767319B2/example-3: camera lens, 9 elements, 85 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 85 / 1.43
HALF_FIELD = 14.312

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.741, 11.5, (1.8042, 46.5)),  # 1
    (273.211, 0.15, None),
    (43.392, 9.0, (1.83481, 42.7)),
    (48.023, 5.082, None),
    (149.419, 2.0, (1.7552, 27.5)),  # 5
    (28.782, 15.17, None),
    (59.027, 4.0, (1.8042, 46.5)),
    (238.251, 1.993, None),
    (INF, 5.691, None),  # 9: stop
    (-42.444, 1.5, (1.7552, 27.5)),  # 10
    (72.53, 3.793, None),
    (-149.425, 2.08, (1.90366, 31.3)),
    (-65.596, 0.15, None),
    (67.405, 6.8, (1.8042, 46.5)),
    (-60.737, 2.0, None),  # 15
    (-89.123, 1.2, (1.62004, 36.3)),
    (51.566, 3.622, None),
    (105.138, 10.7, (1.834, 37.4)),
    (-73.135, 39.35282, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767319B2/example-3")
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
