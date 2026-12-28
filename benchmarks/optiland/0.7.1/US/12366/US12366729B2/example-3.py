"""US12366729B2/example-3: telephoto lens, 17 elements, 298.395 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 298.395 / 2.9
HALF_FIELD = 4.122

ROWS = [  # radius, thickness, (index, Abbe number)
    (444.6622, 5.8, (1.5186, 69.89)),  # 1
    (-1805.3921, 0.3, None),
    (118.6028, 10.8, (1.433852, 95.25)),
    (266.7981, 56.0, None),
    (103.1499, 10.0, (1.433852, 95.25)),  # 5
    (5183.3946, 1.5214, None),
    (106.1505, 6.5, (1.66382, 27.35)),
    (190.2018, 6.5352, None),
    (1830.9853, 2.4, (1.749505, 35.33)),
    (49.1468, 7.2, (1.49782, 82.57)),  # 10
    (102.2136, 26.5599, None),
    (76.9272, 5.7, (1.59349, 66.99)),
    (1556.3561, 3.8258, None),
    (-18858.339, 2.0, (1.48749, 70.31)),
    (108.9124, 4.0, (1.90366, 31.27)),  # 15
    (67.162, 7.078, None),
    (INF, 2.9427, None),  # 17: stop
    (3164.6712, 4.4048, (1.84666, 23.8)),
    (-80.2517, 1.7, (1.673, 38.15)),
    (80.2854, 4.8902, None),  # 20
    (-82.7984, 1.7, (1.744, 44.81)),
    (-141.1755, 3.0, None),
    (98.5101, 2.4324, (1.66446, 35.87)),
    (182.7877, 42.0611, None),
    (97.7414, 6.5, (1.72916, 54.61)),  # 25
    (-177.4418, 4.7096, None),
    (INF, 1.5, (1.5168, 64.14)),
    (INF, 8.9266, None),
    (118.9502, 2.4, (1.72, 43.61)),
    (32.2853, 9.9123, (1.673, 38.15)),  # 30
    (-907.3884, 3.5, None),
    (-99.618, 1.7, (2.001, 29.12)),
    (400.0, 54.5012, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366729B2/example-3")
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
