"""US11860348B2/example-3: zoom lens, 18 elements, 154.5 to 585 mm, f/5.1 to 6.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d7, d12, d24, d26, d28, d33
    1: (154.5, 5.1, 7.97, 3.19, 8.68, 38.93, 25.3, 18.09, 30.52, 15.0),
    2: (312.26, 5.81, 3.96, 59.57, 2.3, 23.6, 19.17, 11.14, 16.75, 57.16),
    3: (585.0, 6.51, 2.12, 109.32, 2.56, 3.38, 1.46, 18.91, 8.33, 95.75),
}


def rows(d5, d7, d12, d24, d26, d28, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (137.343, 10.4, (1.497, 81.5)),  # 1
        (-1178.632, 60.88, None),
        (134.515, 8.51, (1.497, 81.5)),
        (-193.641, 2.0, (1.804, 46.5)),
        (211.141, d5, None),  # 5
        (133.079, 2.94, (1.68893, 31.1)),
        (497.101, d7, None),
        (184.983, 1.0, (1.90043, 37.4)),
        (72.74, 2.8, None),
        (-99.328, 1.0, (1.7859, 44.2)),  # 10
        (74.759, 3.23, (1.85478, 24.8)),
        (-703.689, d12, None),
        (886.009, 4.1, (1.51742, 52.4)),
        (-45.297, 0.15, None),
        (112.007, 5.59, (1.48749, 70.2)),  # 15
        (-31.443, 1.6, (1.90043, 37.4)),
        (-166.051, 2.0, None),
        (-41.628, 1.8, (1.90043, 37.4)),
        (-153.362, 2.05, None),
        (INF, 5.08, None),  # 20: stop
        (-1339.263, 4.46, (1.51742, 52.4)),
        (-38.669, 7.86, None),
        (-617.496, 2.79, (1.51742, 52.4)),
        (-75.09, d24, None),
        (110.379, 1.4, (1.59282, 68.6)),  # 25
        (44.592, d26, None),
        (81.873, 4.83, (1.51742, 52.4)),
        (-93.55, d28, None),
        (179.629, 1.6, (1.497, 81.5)),
        (48.683, 5.64, None),  # 30
        (-49.626, 1.8, (1.497, 81.5)),
        (79.591, 2.79, (1.85478, 24.8)),
        (167.47, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11860348B2/example-3")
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
