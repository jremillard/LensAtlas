"""US8614854B2/example-5: zoom lens, 19 elements, 72.19 to 289.96 mm, f/4.11 to 5.93. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d32, d34
    1: (72.19, 4.11, 16.68, 6.94, 25.69, 3.62, 18.18, 11.59, 3.67, 39.233254),
    2: (135.0, 4.48, 9.1, 36.49, 14.61, 20.9, 11.99, 9.55, 5.83, 39.19526),
    3: (289.96, 5.93, 4.27, 60.94, 1.28, 44.6, 1.62, 1.0, 14.4, 39.209944),
}


def rows(d5, d10, d16, d19, d26, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (143.034, 5.54, (1.48749, 70.2)),  # 1
        (-199.532, 0.15, None),
        (110.703, 6.41, (1.43875, 94.9)),
        (-137.971, 2.4, (1.6134, 44.3)),
        (300.064, d5, None),  # 5
        (209.232, 3.41, (1.80518, 25.4)),
        (-47.67, 1.2, (1.713, 53.9)),
        (55.132, 2.87, None),
        (-59.415, 1.2, (1.83481, 42.7)),
        (169.476, d10, None),  # 10
        (106.222, 1.2, (1.80518, 25.4)),
        (40.48, 4.25, (1.60311, 60.6)),
        (-85.936, 0.15, None),
        (48.559, 3.23, (1.497, 81.5)),
        (-391.738, 1.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-39.939, 1.2, (1.57135, 53)),
        (44.627, 2.34, (1.84666, 23.8)),
        (150.152, d19, None),
        (-88.602, 2.7, (1.7495, 35.3)),  # 20
        (-35.619, 0.15, None),
        (94.899, 4.87, (1.48749, 70.2)),
        (-29.629, 1.0, (1.84666, 23.8)),
        (-108.948, 0.15, None),
        (54.287, 3.31, (1.51633, 64.1)),  # 25
        (-164.837, d26, None),
        (-124.411, 1.1, (1.834, 37.2)),
        (45.989, 4.06, None),
        (81.582, 5.41, (1.80518, 25.4)),
        (-39.047, 5.16, None),  # 30
        (-32.853, 1.1, (1.83481, 42.7)),
        (73.93, d32, None),
        (41.927, 3.56, (1.48749, 70.2)),
        (116.703, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8614854B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
