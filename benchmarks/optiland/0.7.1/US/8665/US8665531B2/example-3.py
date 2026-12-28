"""US8665531B2/example-3: zoom lens, 18 elements, 104.16 to 259.76 mm, f/4.6 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d12, d19, d21, d29, d34
    1: (104.16, 4.6, 11.73, 7.47, 28.17, 3.73, 23.06, 21.31, 70.65),
    2: (166.66, 5.2, 7.4, 38.3, 21.94, 8.19, 12.45, 16.65, 87.69),
    3: (391.0, 5.8, 3.17, 86.68, 10.09, 8.35, 14.14, 0.99, 113.37),
    4: (125.47, 5.2, 9.78, 19.4, 25.27, 6.22, 18.32, 19.76, 77.35),
    5: (259.76, 5.8, 4.76, 65.42, 16.65, 9.25, 7.53, 10.05, 103.45),
}


def rows(d7, d12, d19, d21, d29, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (152.443, 5.1, (1.48749, 70.2)),
        (453.52, 0.15, None),
        (92.654, 3.5, (1.92286, 18.9)),
        (68.395, 1.0, (1.76498, 15)),  # 5
        (74.634, 10.7, (1.497, 81.6)),
        (1331.363, d7, None),
        (887.378, 1.4, (1.72916, 54.7)),
        (58.475, 3.3, None),
        (-53.395, 1.4, (1.6228, 57.1)),  # 10
        (75.053, 2.7, (1.84666, 23.8)),
        (-1214.849, d12, None),
        (-342.979, 4.8, (1.43875, 95)),
        (-33.968, 1.2, None),
        (-34.975, 2.0, (1.6968, 55.5)),  # 15
        (-61.633, 0.2, None),
        (64.436, 3.0, (1.62299, 58.1)),
        (841.03, 2.5, None),
        (INF, d19, None),  # 19: stop
        (-42.941, 2.9, (1.60311, 60.7)),  # 20
        (-60.148, d21, None),
        (-573.63, 3.3, (1.48749, 70.2)),
        (-59.065, 0.15, None),
        (439.883, 1.5, (1.80518, 25.4)),
        (46.846, 1.3, None),  # 25
        (89.48, 3.3, (1.48749, 70.2)),
        (-137.45, 0.15, None),
        (42.901, 4.0, (1.66672, 48.3)),
        (-970.564, d29, None),
        (-824.208, 1.45, (1.8061, 41)),  # 30
        (32.805, 0.33, None),
        (32.322, 4.3, (1.72825, 28.5)),
        (-124.055, 1.45, (1.7725, 49.6)),
        (51.881, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665531B2/example-3")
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
