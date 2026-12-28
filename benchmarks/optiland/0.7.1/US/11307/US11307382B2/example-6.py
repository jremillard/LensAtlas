"""US11307382B2/example-6: camera lens, 12 elements, 82.81 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 82.81 / 1.86
HALF_FIELD = 14.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (173.807, 3.27, (1.618, 63.4)),  # 1
    (-818.806, 0.3, None),
    (39.895, 6.89, (1.497, 81.5)),
    (198.596, 6.01, None),
    (37.106, 4.3, (1.59282, 68.6)),  # 5
    (86.491, 1.58, None),
    (777.888, 1.2, (1.69895, 30.1)),
    (30.01, 14.19, None),
    (INF, 4.15, None),  # 9: stop
    (110.133, 2.44, (1.90043, 37.4)),  # 10
    (-193.363, 1.41, None),
    (-229.105, 3.16, (1.92286, 20.9)),
    (-39.441, 1.0, (1.5927, 35.3)),
    (62.269, 2.24, None),
    (286.618, 0.8, (1.59349, 67)),  # 15
    (37.496, 1.78, None),
    (44.912, 4.04, (1.7725, 49.6)),
    (-135.082, 1.85, None),
    (-37.829, 1.4, (1.69895, 30.1)),
    (69.408, 2.06, None),  # 20
    (44.055, 10.78, (1.618, 63.4)),
    (-42.519, 10.88, None),
    (-27.659, 1.6, (1.5927, 35.3)),
    (-57.25, 14.515448, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11307382B2/example-6")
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
