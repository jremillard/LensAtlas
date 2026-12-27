"""US8503096B2/example-4: camera lens, 8 elements, 16.489 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 16.489 / 1.86
HALF_FIELD = 33.2665

ROWS = [  # radius, thickness, (index, Abbe number)
    (417.2659, 1.4067, (1.48749, 70.4)),  # 1
    (15.9522, 16.89, None),
    (25.4124, 4.2, (1.79015, 47.8)),
    (-66.8989, 0.25, None),
    (13.2095, 1.2, (1.48749, 70.4)),  # 5
    (9.1361, 5.4163, None),
    (INF, 4.71, None),  # 7: stop
    (-9.5345, 0.85, (1.63102, 31.7)),
    (43.3024, 4.4806, (1.73601, 53.8)),
    (-14.1059, 0.15, None),  # 10
    (143.1496, 2.8416, (1.83481, 42.7)),
    (-34.8374, 1.526, None),
    (33.3454, 0.77, (1.90426, 22.5)),
    (16.6838, 5.5536, None),
    (26.5504, 4.3884, (1.7725, 49.6)),  # 15
    (-106.122, 17.309407, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8503096B2/example-4")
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
