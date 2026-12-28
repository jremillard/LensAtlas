"""US9690083B2/table-1: zoom lens, 14 elements, 15.45 to 44.1 mm, f/2.8 to 2.9. Optiland 0.7.1.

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
    1: (15.45, 2.8, 17.5, 2.5, 8.85, 4.7, 2.711804),
    2: (26.0, 2.9, 10.2, 8.47, 6.23, 1.35, 2.710486),
    3: (44.1, 2.9, 5.9, 12.21, 1.48, 2.36, 2.712427),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (31.668, 1.2, (1.8081, 22.8)),  # 1
        (22.349, 5.0, (1.497, 81.6)),
        (918.122, 3.54, None),
        (21.783, 3.85, (1.497, 81.6)),
        (205.847, d5, None),  # 5
        (-252.348, 0.9, (1.816, 46.6)),
        (13.19, 0.75, None),
        (215.787, 1.0, (1.7725, 49.6)),
        (7.859, 2.45, (1.84666, 23.8)),
        (119.798, 0.9, None),  # 10
        (-15.177, 0.9, (1.816, 46.6)),
        (268.441, d12, None),
        (INF, 1.0, None),  # 13: stop
        (41.749, 2.6, (1.62041, 60.3)),
        (-8.616, 0.9, (1.85026, 32.3)),  # 15
        (-18.303, d16, None),
        (11.173, 2.1, (1.618, 63.4)),
        (20.035, 1.1, None),
        (9.392, 3.3, (1.43875, 95)),
        (49.987, 1.0, (1.801, 35)),  # 20
        (8.185, 0.5, None),
        (13.28, 2.75, (1.834, 37.2)),
        (-22.894, 1.85, None),
        (-9.118, 1.0, (1.74077, 27.8)),
        (-21.41, 8.65, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9690083B2/table-1")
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
