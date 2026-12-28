"""US9784950B2/table-16: zoom lens, 14 elements, 15.48 to 43.72 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.48, 2.9, 17.7, 2.5, 9.46, 9.49, 0.676762),
    2: (26.0, 2.9, 10.4, 12.22, 6.84, 2.4, 0.675474),
    3: (43.72, 2.9, 6.1, 18.57, 1.6, 1.28, 0.682873),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (53.022, 1.2, (1.8081, 22.8)),  # 1
        (33.737, 3.7, (1.497, 81.6)),
        (INF, 4.58, None),
        (24.408, 3.3, (1.48749, 70.2)),
        (160.088, d5, None),  # 5
        (-39.224, 0.9, (1.755, 52.3)),
        (11.146, 1.28, None),
        (-23.058, 1.0, (1.72916, 54.7)),
        (-86.125, 0.1, None),
        (15.389, 2.0, (1.84666, 23.8)),  # 10
        (500.0, 0.9, (1.72916, 54.7)),
        (21.977, d12, None),
        (INF, 1.0, None),  # 13: stop
        (61.966, 2.4, (1.60311, 60.7)),
        (-11.543, 0.9, (1.85026, 32.3)),  # 15
        (-23.543, d16, None),
        (11.096, 2.1, (1.618, 63.4)),
        (-132.586, 0.1, None),
        (12.995, 3.26, (1.43875, 95)),
        (-19.17, 1.0, (1.744, 44.8)),  # 20
        (11.064, 3.92, None),
        (21.949, 3.99, (1.8061, 33.3)),
        (-31.758, 1.32, None),
        (-8.96, 0.95, (1.8081, 22.8)),
        (-21.977, 9.16, None),  # 25
        (INF, 1.2, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9784950B2/table-16")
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
