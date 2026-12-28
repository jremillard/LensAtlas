"""US11860348B2/example-7: zoom lens, 22 elements, 205.01 to 389.96 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d7, d13, d17, d33, d36
    1: (205.01, 4.1, 6.02, 2.25, 7.2, 45.56, 3.09, 72.56),
    2: (281.28, 4.1, 4.4, 27.33, 3.69, 23.99, 4.83, 70.82),
    3: (389.96, 4.1, 3.18, 52.64, 1.0, 1.37, 3.08, 72.57),
}


def rows(d7, d13, d17, d33, d36):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (400.0, 5.6, (1.59349, 67)),  # 1
        (INF, 0.3, None),
        (154.576, 9.97, (1.43387, 95.1)),
        (-1622.495, 43.14, None),
        (122.825, 9.47, (1.43875, 94.7)),  # 5
        (-328.709, 2.4, (1.6134, 44.3)),
        (126.402, d7, None),
        (129.51, 3.49, (1.48749, 70.2)),
        (209.619, 6.88, None),
        (147.953, 1.8, (1.54072, 47.2)),  # 10
        (48.454, 7.56, None),
        (-127.286, 1.7, (1.53775, 74.7)),
        (218.082, d13, None),
        (70.892, 3.96, (1.85478, 24.8)),
        (213.26, 3.27, None),  # 15
        (-134.064, 1.8, (1.59282, 68.6)),
        (155.534, d17, None),
        (115.739, 4.42, (1.497, 81.5)),
        (-428.709, 0.14, None),
        (58.479, 5.23, (1.497, 81.5)),  # 20
        (233.567, 19.97, None),
        (INF, 0.01, None),  # 22: stop
        (90.337, 2.91, (1.497, 81.5)),
        (205.595, 1.25, None),
        (-978.689, 2.0, (1.8707, 40.7)),  # 25
        (56.242, 2.53, None),
        (92.105, 1.8, (1.92286, 20.9)),
        (64.222, 5.6, (1.497, 81.5)),
        (-136.344, 0.15, None),
        (96.638, 2.69, (1.90366, 31.3)),  # 30
        (330.341, 0.96, None),
        (53.9, 3.96, (1.48749, 70.2)),
        (162.524, d33, None),
        (-674.987, 3.17, (1.85478, 24.8)),
        (-68.844, 1.3, (1.7495, 35.3)),  # 35
        (60.778, d36, None),
        (123.6, 1.98, (1.497, 81.5)),
        (66.985, 9.94, None),
        (77.72, 7.14, (1.6134, 44.3)),
        (-111.444, 15.91, None),  # 40
        (-89.491, 1.98, (1.497, 81.5)),
        (156.732, 39.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11860348B2/example-7")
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
