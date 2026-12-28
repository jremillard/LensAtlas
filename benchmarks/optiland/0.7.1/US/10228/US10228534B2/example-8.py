"""US10228534B2/example-8: telephoto lens, 15 elements, 392 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392 / 2.92
HALF_FIELD = 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (385.526, 13.44, (1.51823, 58.9)),  # 1
    (-571.729, 77.0, None),
    (138.51, 20.2, (1.43387, 95.1)),
    (-239.954, 0.88, None),
    (-236.997, 4.45, (1.72047, 34.7)),  # 5
    (413.62, 1.96, None),
    (89.685, 13.98, (1.497, 81.5)),
    (401.26, 1.0, None),
    (73.362, 4.0, (1.51633, 64.1)),
    (55.381, 23.34, None),  # 10
    (676.714, 8.83, (1.80809, 22.8)),
    (-131.916, 2.5, (1.85025, 30.1)),
    (177.931, 57.54, None),
    (INF, 6.99, None),  # 14: stop
    (389.162, 1.9, (1.83481, 42.7)),  # 15
    (50.248, 10.2, (1.59522, 67.7)),
    (-104.244, 21.3, None),
    (62.38, 4.41, (1.80518, 25.4)),
    (-125.782, 1.62, (1.62299, 58.2)),
    (29.348, 4.45, None),  # 20
    (-76.872, 1.5, (1.7725, 49.6)),
    (90.429, 3.4, None),
    (62.033, 5.17, (1.738, 32.3)),
    (-269.003, 11.3, None),
    (63.333, 7.28, (1.738, 32.3)),  # 25
    (-65.54, 1.5, (1.92286, 18.9)),
    (179.797, 60.88, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-8")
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
