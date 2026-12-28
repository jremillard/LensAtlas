"""US11428910B2/example-1: telephoto lens, 17 elements, 392 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 392 / 2.9
HALF_FIELD = 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (147.291, 15.31, (1.59522, 67.74)),  # 1
    (497.553, 135.95, None),
    (93.917, 15.46, (1.437, 95.1)),
    (-169.659, 1.5, (1.8061, 33.27)),
    (85.058, 2.78, None),  # 5
    (81.98, 11.17, (1.437, 95.1)),
    (INF, 30.12, None),
    (64.7, 7.23, (1.89286, 20.36)),
    (117.746, 0.2, None),
    (53.244, 2.0, (1.834, 37.16)),  # 10
    (34.348, 8.98, (1.437, 95.1)),
    (71.295, 7.95, None),
    (INF, 5.0, None),  # 13: stop
    (-424.241, 1.6, (1.618, 63.4)),
    (56.377, 38.46, None),  # 15
    (192.506, 1.4, (1.89286, 20.36)),
    (120.766, 4.96, (1.51742, 52.43)),
    (-71.885, 1.0, None),
    (61.529, 4.26, (1.8061, 33.27)),
    (-244.681, 1.2, (1.53775, 74.7)),  # 20
    (29.916, 6.46, None),
    (-88.814, 1.2, (1.72916, 54.68)),
    (62.251, 2.54, None),
    (94.888, 4.0, (1.65412, 39.68)),
    (-343.957, 6.25, None),  # 25
    (45.503, 9.29, (1.64769, 33.79)),
    (-81.9, 1.7, (1.8081, 22.76)),
    (81.305, 6.55, None),
    (64.484, 5.47, (1.56732, 42.82)),
    (294.428, 39.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11428910B2/example-1")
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
