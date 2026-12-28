"""US9690083B2/table-4: zoom lens, 14 elements, 15.45 to 43.85 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.6, 2.6, 7.23, 6.38, 7.507815),
    2: (26.0, 2.9, 10.2, 8.84, 5.69, 1.68, 7.512066),
    3: (43.85, 2.9, 5.9, 13.04, 1.6, 1.58, 7.498146),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (32.71, 1.2, (1.8081, 22.8)),  # 1
        (22.977, 7.0, (1.497, 81.6)),
        (642.613, 3.78, None),
        (24.052, 3.9, (1.497, 81.6)),
        (343.63, d5, None),  # 5
        (INF, 0.9, (1.816, 46.6)),
        (16.669, 0.65, None),
        (-76.672, 1.0, (1.7725, 49.6)),
        (8.141, 2.45, (1.84666, 23.8)),
        (151.581, 0.75, None),  # 10
        (-17.229, 0.9, (1.816, 46.6)),
        (64.233, d12, None),
        (INF, 1.0, None),  # 13: stop
        (79.73, 2.5, (1.63854, 55.4)),
        (-10.326, 0.9, (1.91082, 35.2)),  # 15
        (-20.877, d16, None),
        (12.14, 3.0, (1.618, 63.4)),
        (39.593, 1.15, None),
        (9.082, 3.5, (1.497, 81.6)),
        (90.187, 1.0, (1.801, 35)),  # 20
        (7.652, 0.55, None),
        (13.401, 2.8, (1.83481, 42.7)),
        (-21.3, 0.85, None),
        (-9.404, 1.85, (1.74077, 27.8)),
        (-21.16, 5.0, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-4")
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
