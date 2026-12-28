"""US9395520B2/example-3: telephoto lens, 19 elements, 296.636 mm, f/4.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 296.636 / 4.13
HALF_FIELD = 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.0, 6.5, (1.48749, 70.23)),  # 1
    (163.286, 8.7, None),
    (67.218, 12.0, (1.48749, 70.23)),
    (-1613.765, 2.0, (1.7725, 49.6)),
    (219.58, 26.2, None),  # 5
    (65.771, 2.0, (1.8044, 39.59)),
    (35.383, 11.5, (1.43875, 94.93)),
    (-297.854, 1.0, None),
    (INF, 0.1, None),
    (46.341, 7.3, (1.43875, 94.93)),  # 10
    (-244.075, 2.0, (1.755, 52.32)),
    (86.236, 1.6, None),
    (INF, 1.0, None),
    (-155.994, 2.0, (1.834, 37.16)),
    (43.082, 6.005, (1.74, 28.3)),  # 15
    (-186.865, 0.0, None),
    (INF, 10.058, None),
    (INF, 12.186, None),  # 18: stop
    (151.273, 2.2, (1.84666, 23.78)),
    (-169.72, 0.1, None),  # 20
    (-169.72, 0.9, (1.804, 46.57)),
    (27.611, 20.399, None),
    (31.737, 1.0, (1.92286, 18.9)),
    (22.839, 4.9, (1.57135, 52.95)),
    (-187.931, 0.1, None),  # 25
    (INF, 3.272, None),
    (78.111, 3.3, (1.84666, 23.78)),
    (-49.169, 0.1, None),
    (-49.169, 0.9, (1.7725, 49.6)),
    (19.331, 4.379, None),  # 30
    (-27.665, 0.8, (1.72916, 54.68)),
    (188.751, 3.3, None),
    (71.535, 3.85, (1.6668, 33.05)),
    (-73.227, 1.0, None),
    (51.022, 8.1, (1.53172, 48.84)),  # 35
    (-24.541, 1.5, (1.92286, 18.9)),
    (-35.734, 32.819626, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9395520B2/example-3")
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
