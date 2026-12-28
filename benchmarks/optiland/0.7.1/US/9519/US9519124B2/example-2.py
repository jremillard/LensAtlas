"""US9519124B2/example-2: telephoto lens, 18 elements, 293.996 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 293.996 / 4.1
HALF_FIELD = 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (191.955, 5.2, (1.48749, 70.23)),  # 1
    (917.171, 8.0, None),
    (65.708, 11.2, (1.48749, 70.23)),
    (645.369, 2.0, (1.762, 40.1)),
    (233.489, 33.376, None),  # 5
    (68.978, 2.0, (1.8044, 39.59)),
    (37.317, 9.4, (1.43875, 94.93)),
    (242.015, 2.323, None),
    (40.4, 8.6, (1.43875, 94.93)),
    (-185.461, 2.0, (1.7725, 49.6)),  # 10
    (49.376, 7.291, None),
    (INF, 3.0, None),  # 12: stop
    (98.106, 4.0, (1.8081, 22.76)),
    (1031.019, 17.758, None),
    (154.804, 2.6, (1.80518, 25.42)),  # 15
    (-139.36, 0.1, None),
    (-139.36, 1.5, (1.755, 52.32)),
    (28.243, 19.889, None),
    (30.165, 1.0, (1.84666, 23.78)),
    (18.508, 4.9, (1.53996, 59.46)),  # 20
    (-121.485, 3.0, None),
    (198.48, 3.0, (1.84666, 23.78)),
    (-185.101, 0.1, None),
    (-185.101, 0.9, (1.7725, 49.6)),
    (24.785, 4.7, None),  # 25
    (-35.23, 0.8, (1.72916, 54.68)),
    (527.966, 4.702, None),
    (51.272, 6.2, (1.6398, 34.46)),
    (-38.027, 1.0, None),
    (123.48, 7.0, (1.53172, 48.84)),  # 30
    (-38.505, 1.5, (1.85026, 32.27)),
    (-171.204, 33.413639, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9519124B2/example-2")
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
