"""US11314066B2/example-10: camera lens, 16 elements, 72.1 mm, f/4.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 72.1 / 4.68
HALF_FIELD = 16.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (339.1302, 3.342, (1.48749, 70.32)),  # 1
    (-1748.8042, 0.2, None),
    (113.334, 1.7, (1.62004, 36.4)),
    (62.3111, 8.286, (1.497, 81.73)),
    (-790.8224, 2.0, None),  # 5
    (452.0591, 1.3, (1.804, 46.6)),
    (41.1492, 4.042, None),
    (41.3304, 3.091, (1.68893, 31.16)),
    (98.8092, 4.158, None),
    (-68.4923, 1.0, (1.7, 48.1)),  # 10
    (36.0772, 3.318, (1.80518, 25.45)),
    (117.8747, 45.791, None),
    (180.8711, 3.54, (1.804, 46.6)),
    (-64.2101, 0.2, None),
    (40.7438, 5.229, (1.497, 81.73)),  # 15
    (-52.5435, 1.2, (1.85026, 32.35)),
    (200.0407, 1.376, None),
    (INF, 29.471, None),  # 18: stop
    (68.3281, 1.2, (1.71736, 29.57)),
    (20.1023, 6.0, (1.56732, 42.58)),  # 20
    (-61.5874, 2.0, None),
    (188.7697, 2.905, (1.72825, 28.38)),
    (-56.4394, 0.719, None),
    (-72.6983, 1.0, (1.804, 46.6)),
    (30.93, 16.057, None),  # 25
    (-22.2025, 1.3, (1.6968, 55.52)),
    (-38.2594, 0.2, None),
    (95.0769, 3.373, (1.8061, 40.97)),
    (-205.8129, 38.319131, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314066B2/example-10")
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
