"""US9253382B2/example-1: zoom lens, 15 elements, 56.58 to 241.47 mm, f/4.15 to 5.88. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26
    1: (56.58, 4.15, 13.57, 7.0, 29.92, 21.9, 2.0, 4.47),
    2: (134.04, 5.15, 5.82, 38.31, 12.19, 14.16, 5.04, 26.9),
    3: (241.47, 5.88, 3.24, 58.0, 1.0, 17.23, 4.0, 36.06),
}


def rows(d5, d10, d16, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (75.822, 4.04, (1.48749, 70.2)),  # 1
        (-1012.039, 0.15, None),
        (103.585, 1.5, (1.65412, 39.7)),
        (40.402, 6.21, (1.48749, 70.2)),
        (309.896, d5, None),  # 5
        (-175.936, 1.0, (1.72916, 54.7)),
        (21.469, 3.11, (1.84666, 23.8)),
        (56.355, 1.83, None),
        (-46.811, 1.0, (1.804, 46.6)),
        (301.065, d10, None),  # 10
        (60.758, 3.11, (1.618, 63.3)),
        (-57.019, 7.14, None),
        (32.897, 4.48, (1.51633, 64.1)),
        (-37.17, 1.0, (1.90366, 31.3)),
        (151.138, 2.0, None),  # 15
        (INF, d16, None),  # 16: stop
        (-2306.862, 1.0, (1.7495, 35.3)),
        (37.719, 0.83, None),
        (82.429, 2.64, (1.60311, 60.6)),
        (-39.842, 0.1, None),  # 20
        (25.327, 2.34, (1.54072, 47.2)),
        (87.278, d22, None),
        (-48.163, 1.33, (1.80518, 25.4)),
        (-31.164, 4.85, None),
        (-26.539, 0.7, (1.51823, 58.9)),  # 25
        (40.439, d26, None),
        (44.282, 1.55, (1.68893, 31.1)),
        (59.437, 37.49, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9253382B2/example-1")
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
