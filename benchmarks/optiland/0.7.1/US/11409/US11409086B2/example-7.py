"""US11409086B2/example-7: zoom lens, 16 elements, 51.25 to 244.5 mm, f/4.64 to 6.42. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d25, d29
    1: (51.25, 4.64, 16.3, 11.4, 39.608, 3.0, 27.581, 17.052),
    2: (86.18, 5.26, None, 36.275, 23.775, 7.122, 23.8, 20.583),
    3: (244.5, 6.42, None, 71.915, 3.0, 3.754, 25.132, 40.472),
}


def rows(d5, d10, d22, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (92.46664, 4.09, (1.5168, 64.1)),  # 1
        (-1965.9773, 0.1, None),
        (130.30808, 2.3, (1.60342, 38)),
        (43.48647, 6.3, (1.48749, 70.3)),
        (450.0, d5, None),  # 5
        (268.80354, 1.2, (1.7725, 49.6)),
        (44.43348, 2.59, None),
        (-37.26227, 1.2, (1.8061, 41)),
        (52.7428, 2.22, (1.94595, 18)),
        (-328.24497, d10, None),  # 10
        (49.7908, 4.69, (1.497, 81.6)),
        (-28.1755, 1.25, (1.90366, 31.3)),
        (-81.07604, 0.1, None),
        (35.34536, 2.53, (1.56883, 56)),
        (-578.67604, 2.0, None),  # 15
        (INF, 12.554, None),  # 16: stop
        (44.40415, 1.65, (1.902, 25.3)),
        (21.10839, 0.955, None),
        (85.0, 2.21, (1.744, 44.8)),
        (-85.0001, 0.1, None),  # 20
        (19.81161, 2.36, (1.744, 44.8)),
        (33.30793, d22, None),
        (38.31794, 2.49, (1.80518, 25.4)),
        (-34.14118, 1.25, (1.8044, 39.6)),
        (20.46917, d25, None),  # 25
        (-37.68147, 3.32, (1.56384, 60.7)),
        (-19.16939, 0.32, None),
        (-23.26939, 1.25, (1.91082, 35.2)),
        (-48.50735, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11409086B2/example-7")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
