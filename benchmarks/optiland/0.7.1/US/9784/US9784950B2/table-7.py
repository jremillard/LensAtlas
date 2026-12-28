"""US9784950B2/table-7: zoom lens, 14 elements, 15.49 to 44.26 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.49, 2.9, 17.7, 1.65, 9.66, 10.48, 0.565755),
    2: (21.5, 2.9, 12.5, 9.04, 8.0, 4.75, 0.554846),
    3: (44.26, 2.9, 6.0, 18.89, 1.67, 1.24, 0.514794),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.454, 1.2, (1.8081, 22.8)),  # 1
        (31.513, 4.3, (1.497, 81.6)),
        (-1136.453, 4.8, None),
        (31.062, 3.3, (1.48749, 70.2)),
        (290.0, d5, None),  # 5
        (-268.049, 1.0, (1.72916, 54.7)),
        (24.813, 1.0, None),
        (-24.908, 1.0, (1.72916, 54.7)),
        (14.015, 1.0, None),
        (13.803, 2.3, (1.84666, 23.8)),  # 10
        (102.117, 1.0, (1.7725, 49.6)),
        (20.825, d12, None),
        (INF, 0.9, None),  # 13: stop
        (60.625, 2.6, (1.6968, 55.5)),
        (-10.254, 1.0, (1.85026, 32.3)),  # 15
        (-23.233, d16, None),
        (19.445, 2.2, (1.6968, 55.5)),
        (85.0, 0.3, None),
        (9.052, 3.0, (1.497, 81.6)),
        (75.329, 1.0, (1.72342, 38)),  # 20
        (8.916, 5.2, None),
        (20.759, 2.3, (1.603, 65.5)),
        (-31.716, 2.5, None),
        (-9.887, 1.0, (1.56732, 42.8)),
        (-16.626, 9.28, None),  # 25
        (INF, 1.05, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9784950B2/table-7")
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
