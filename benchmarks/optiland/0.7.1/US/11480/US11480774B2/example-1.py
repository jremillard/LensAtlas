"""US11480774B2/example-1: camera lens, 12 elements, 82.45 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 82.45 / 2.06
HALF_FIELD = 14.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (114.175, 3.19, (1.60311, 60.6)),  # 1
    (2010.098, 0.5, None),
    (61.533, 3.2, (1.60311, 60.6)),
    (122.66, 6.6, None),
    (42.821, 5.01, (1.497, 81.5)),  # 5
    (272.642, 7.5, None),
    (-147.348, 1.3, (1.68893, 31.1)),
    (37.962, 4.9, None),
    (INF, 2.86, None),  # 9: stop
    (114.201, 1.3, (1.84666, 23.8)),  # 10
    (46.967, 6.4, (1.90043, 37.4)),
    (-90.592, 2.52, None),
    (-78.073, 1.15, (1.72047, 34.7)),
    (57.128, 0.49, None),
    (86.252, 2.39, (1.804, 46.5)),  # 15
    (-333.048, 2.22, None),
    (-284.806, 2.58, (1.92286, 20.9)),
    (-51.857, 0.85, None),
    (-57.965, 0.94, (1.834, 37.2)),
    (57.965, 6.96, None),  # 20
    (52.408, 9.02, (1.83481, 42.7)),
    (-63.153, 13.69, None),
    (-34.104, 1.7, (1.84666, 23.8)),
    (-95.879, 17.6, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480774B2/example-1")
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
