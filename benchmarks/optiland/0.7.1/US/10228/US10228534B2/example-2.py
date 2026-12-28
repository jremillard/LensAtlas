"""US10228534B2/example-2: telephoto lens, 17 elements, 780 mm, f/5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 780 / 5.8
HALF_FIELD = 1.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (304.232, 11.77, (1.59551, 39.2)),  # 1
    (-3473.263, 130.0, None),
    (135.555, 14.53, (1.43387, 95.1)),
    (-474.298, 0.42, None),
    (-431.027, 4.0, (1.738, 32.3)),  # 5
    (247.15, 3.0, None),
    (88.485, 12.33, (1.43387, 95.1)),
    (462.085, 1.0, None),
    (73.802, 4.5, (1.65412, 39.7)),
    (57.758, 35.94, None),  # 10
    (249.332, 8.55, (1.80809, 22.8)),
    (-145.324, 2.6, (1.85478, 24.8)),
    (149.847, 54.41, None),
    (INF, 6.99, None),  # 14: stop
    (236.895, 1.9, (1.83481, 42.7)),  # 15
    (79.511, 5.11, (1.53775, 74.7)),
    (-211.462, 41.94, None),
    (270.103, 2.34, (1.80518, 25.4)),
    (-92.625, 1.62, (1.62299, 58.2)),
    (39.986, 2.11, None),  # 20
    (-65.825, 1.57, (1.7725, 49.6)),
    (149.119, 2.19, None),
    (80.993, 3.17, (1.6398, 34.5)),
    (-114.908, 50.87, None),
    (-494.014, 7.22, (1.6727, 32.1)),  # 25
    (-29.034, 1.8, (1.83481, 42.7)),
    (143.833, 1.45, None),
    (81.978, 9.87, (1.738, 32.3)),
    (-38.887, 1.8, (1.92286, 18.9)),
    (-74.668, 65.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-2")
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
