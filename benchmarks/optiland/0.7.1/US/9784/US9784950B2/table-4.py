"""US9784950B2/table-4: zoom lens, 14 elements, 15.51 to 44.28 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.51, 2.9, 17.6, 1.65, 9.66, 10.48, 0.559528),
    2: (21.53, 2.9, 12.5, 9.04, 8.0, 4.76, 0.547569),
    3: (44.28, 2.9, 6.0, 18.89, 1.67, 1.24, 0.510203),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.47, 1.2, (1.8081, 22.8)),  # 1
        (31.462, 4.3, (1.497, 81.6)),
        (-1288.781, 4.8, None),
        (31.049, 3.3, (1.48749, 70.2)),
        (300.0, d5, None),  # 5
        (-271.357, 1.0, (1.72916, 54.7)),
        (24.869, 1.0, None),
        (-24.895, 1.0, (1.72916, 54.7)),
        (14.025, 1.0, None),
        (13.811, 2.3, (1.84666, 23.8)),  # 10
        (106.194, 1.0, (1.7725, 49.6)),
        (20.845, d12, None),
        (INF, 0.9, None),  # 13: stop
        (61.019, 2.6, (1.6968, 55.5)),
        (-10.237, 1.0, (1.85026, 32.3)),  # 15
        (-23.289, d16, None),
        (19.488, 2.2, (1.6968, 55.5)),
        (90.0, 0.3, None),
        (9.058, 3.0, (1.497, 81.6)),
        (77.335, 1.0, (1.72342, 38)),  # 20
        (8.914, 5.2, None),
        (20.839, 2.3, (1.603, 65.5)),
        (-31.652, 2.5, None),
        (-9.926, 1.0, (1.56732, 42.8)),
        (-16.919, 9.28, None),  # 25
        (INF, 1.05, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9784950B2/table-4")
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
