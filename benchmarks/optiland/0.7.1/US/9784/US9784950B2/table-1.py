"""US9784950B2/table-1: zoom lens, 14 elements, 15.5 to 44.04 mm, f/2.9. Optiland 0.7.1.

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
    1: (15.5, 2.9, 17.6, 1.65, 9.67, 10.48, 0.557014),
    2: (21.49, 2.9, 12.5, 9.04, 8.0, 4.76, 0.552066),
    3: (44.04, 2.9, 6.0, 18.89, 1.69, 1.22, 0.523546),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.554, 1.2, (1.8081, 22.8)),  # 1
        (31.451, 4.3, (1.497, 81.6)),
        (-2061.947, 4.8, None),
        (31.427, 3.3, (1.48749, 70.2)),
        (390.0, d5, None),  # 5
        (-273.977, 1.0, (1.72916, 54.7)),
        (25.016, 1.0, None),
        (-24.825, 1.0, (1.72916, 54.7)),
        (14.042, 1.0, None),
        (13.805, 2.3, (1.84666, 23.8)),  # 10
        (106.188, 1.0, (1.7725, 49.6)),
        (20.854, d12, None),
        (INF, 0.9, None),  # 13: stop
        (60.94, 2.6, (1.6968, 55.5)),
        (-10.246, 1.0, (1.85026, 32.3)),  # 15
        (-23.254, d16, None),
        (19.427, 2.2, (1.6968, 55.5)),
        (85.0, 0.3, None),
        (9.058, 3.0, (1.497, 81.6)),
        (74.966, 1.0, (1.72342, 38)),  # 20
        (8.918, 5.2, None),
        (20.735, 2.3, (1.603, 65.5)),
        (-31.228, 2.5, None),
        (-9.86, 1.0, (1.56732, 42.8)),
        (-16.841, 9.28, None),  # 25
        (INF, 1.05, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9784950B2/table-1")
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
