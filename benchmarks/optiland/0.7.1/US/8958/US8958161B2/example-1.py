"""US8958161B2/example-1: zoom lens, 16 elements, 53.6 to 105.6 mm, f/2.34 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d14, d16, d26
    1: (53.6, 2.34, 13.75, 20.35, 28.13, 2.77, 17.63, 8.83),
    2: (75.31, 2.6, 9.85, 33.32, 15.01, 2.83, 8.78, 17.77),
    3: (105.6, 2.81, 7.05, 44.08, 3.65, 1.26, 1.59, 27.13),
}


def rows(d5, d10, d14, d16, d26):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (123.308, 9.85, (1.487, 70.2)),  # 1
        (-106.082, 3.16, (1.72, 46)),
        (-188.372, 0.22, None),
        (65.115, 4.05, (1.516, 64.1)),
        (90.459, d5, None),  # 5
        (238.217, 1.65, (1.603, 60.6)),
        (26.675, 7.52, None),
        (-60.008, 1.4, (1.516, 64.1)),
        (30.708, 3.4, (1.799, 42.2)),
        (207.738, d10, None),  # 10
        (INF, 3.83, None),  # 11: stop
        (-25.981, 1.83, (1.698, 30.1)),
        (56.193, 7.1, (1.696, 55.5)),
        (-46.339, d14, None),
        (-479.991, 4.05, (1.808, 22.7)),  # 15
        (-53.463, d16, None),
        (33.545, 4.75, (1.808, 22.7)),
        (63.732, 4.19, None),
        (-119.184, 2.53, (1.516, 64.1)),
        (-82.12, 3.54, None),  # 20
        (92.619, 1.72, (1.805, 25.4)),
        (20.404, 13.75, (1.603, 60.6)),
        (-116.593, 2.03, None),
        (-38.474, 1.95, (1.806, 33.3)),
        (38.482, 7.35, (1.516, 64.1)),  # 25
        (-56.368, d26, None),
        (88.275, 5.05, (1.805, 25.4)),
        (-167.93, 3.94, None),
        (INF, 1.5, None),
        (INF, 28.0, (1.516, 64.1)),  # 30
        (INF, 7.82, (1.516, 64.1)),
        (INF, 2.04, None),
        (INF, 19.5, (1.805, 25.4)),
        (INF, 3.1, None),
        (INF, 1.32, (1.516, 64.1)),  # 35
        (INF, 2.08, None),
        (INF, 0.7, (1.516, 64.1)),
        (INF, 1.24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8958161B2/example-1")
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
