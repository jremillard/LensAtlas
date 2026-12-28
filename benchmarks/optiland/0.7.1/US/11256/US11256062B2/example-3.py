"""US11256062B2/example-3: camera lens, 14 elements, 95.36 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 95.36 / 2.92
HALF_FIELD = 12.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.562, 5.96, (1.61997, 63.9)),  # 1
    (-108.83, 0.5, None),
    (51.135, 4.21, (1.59282, 68.6)),
    (524.98, 1.35, None),
    (-119.027, 1.2, (2.00069, 25.5)),  # 5
    (180.43, 1.5, None),
    (76.44, 2.82, (1.59282, 68.6)),
    (-2773.639, 1.56, None),
    (645.509, 1.0, (1.95375, 32.3)),
    (49.544, 2.04, None),  # 10
    (-413.41, 1.0, (2.001, 29.1)),
    (30.426, 4.22, (1.95906, 17.5)),
    (518.367, 29.38, None),
    (INF, 0.75, None),  # 14: stop
    (123.605, 3.65, (1.883, 40.8)),  # 15
    (-76.877, 0.2, None),
    (64.331, 5.67, (1.67003, 47.2)),
    (-38.033, 1.1, (1.95906, 17.5)),
    (-90.082, 2.21, None),
    (-107.861, 4.72, (1.95906, 17.5)),  # 20
    (-33.963, 1.5, (1.72825, 28.5)),
    (54.658, 27.03, None),
    (-27.65, 1.5, (1.883, 40.8)),
    (-1214.212, 0.15, None),
    (106.154, 4.1, (1.53172, 48.8)),  # 25
    (-81.52, 15.84, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256062B2/example-3")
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
