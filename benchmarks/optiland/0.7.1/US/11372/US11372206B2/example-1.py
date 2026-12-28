"""US11372206B2/example-1: camera lens, 15 elements, 84.92 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 84.92 / 2.92
HALF_FIELD = 14.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (119.769, 4.95, (1.59522, 67.7)),  # 1
    (-78.387, 0.2, None),
    (42.021, 3.75, (1.6968, 55.5)),
    (261.454, 1.33, None),
    (-96.584, 1.2, (1.92286, 18.9)),  # 5
    (415.073, 1.6, None),
    (261.175, 1.0, (1.69895, 30.1)),
    (37.911, 0.26, None),
    (41.132, 3.54, (1.83481, 42.7)),
    (-1723.422, 1.6, None),  # 10
    (-1684.155, 1.0, (2.001, 29.1)),
    (35.839, 2.62, None),
    (-91.834, 1.0, (1.883, 40.8)),
    (30.951, 3.81, (1.95906, 17.5)),
    (-3300.626, 18.19, None),  # 15
    (INF, 0.72, None),  # 16: stop
    (110.584, 4.65, (1.7725, 49.6)),
    (-50.295, 0.2, None),
    (55.762, 7.23, (1.603, 65.4)),
    (-27.411, 1.1, (1.84666, 23.8)),  # 20
    (-51.442, 1.6, None),
    (-47.643, 3.03, (2.00069, 25.5)),
    (-26.469, 1.1, (1.68414, 46.5)),
    (77.082, 31.78, None),
    (-26.369, 1.5, (1.92119, 24)),  # 25
    (-956.338, 1.23, None),
    (72.751, 7.94, (1.51633, 64.1)),
    (-50.417, 10.6, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372206B2/example-1")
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
