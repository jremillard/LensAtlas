"""US10429609B2/embodiment-2: telephoto lens, 16 elements, 292.46 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 292.46 / 2.9
HALF_FIELD = 4.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (99.464, 14.87, (1.5927, 35.3)),  # 1
    (456.909, 64.58, None),
    (80.681, 11.9, (1.43387, 95.1)),
    (-167.967, 0.15, None),
    (-166.869, 2.3, (1.85478, 24.8)),  # 5
    (51.072, 0.15, None),
    (50.726, 11.6, (1.43387, 95.1)),
    (-770.506, 10.68, None),
    (59.715, 3.81, (1.89286, 20.4)),
    (74.063, 8.36, None),  # 10
    (58.185, 2.0, (1.65412, 39.7)),
    (45.596, 1.04, None),
    (51.918, 6.42, (1.90366, 31.3)),
    (206.154, 3.0, None),
    (INF, 2.91, None),  # 15: stop
    (2015.159, 1.9, (1.91082, 35.3)),
    (32.641, 3.5, (1.84666, 23.8)),
    (43.038, 17.66, None),
    (64.61, 5.62, (1.497, 81.5)),
    (-78.046, 1.0, None),  # 20
    (469.814, 3.84, (1.85478, 24.8)),
    (-64.21, 1.5, (1.60311, 60.6)),
    (33.512, 7.59, None),
    (-47.827, 1.5, (1.60311, 60.6)),
    (93.98, 2.8, None),  # 25
    (77.014, 6.4, (1.59551, 39.2)),
    (-82.425, 0.42, None),
    (108.793, 10.03, (1.85478, 24.8)),
    (-32.591, 2.0, (1.89286, 20)),
    (1236.437, 0.19, None),  # 30
    (INF, 2.2, (1.51633, 64.1)),
    (INF, 62.03, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429609B2/embodiment-2")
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
