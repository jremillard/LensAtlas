"""US9798122B2/table-19: zoom lens, 19 elements, 72.01 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d23, d36
    1: (72.01, 2.9, 17.1, 3.33, 26.13, 8.6, 36.84, 46.800373),
    2: (100.0, 2.9, 12.2, 20.39, 20.55, 12.46, 21.5, 46.797649),
    3: (194.0, 2.9, 6.2, 42.38, 4.0, 26.71, 1.8, 46.812576),
}


def rows(d8, d16, d21, d23, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (309.6, 2.1, (1.8061, 33.3)),  # 1
        (85.789, 0.2, None),
        (85.437, 9.0, (1.497, 81.6)),
        (300.0, 0.5, None),
        (109.735, 10.4, (1.435, 95)),  # 5
        (-324.713, 0.2, None),
        (89.923, 7.4, (1.59282, 68.6)),
        (488.29, d8, None),
        (-515.875, 5.2, (1.90366, 31.3)),
        (-57.732, 1.4, (1.816, 46.6)),  # 10
        (57.732, 5.3, None),
        (-129.592, 1.3, (1.59282, 68.6)),
        (45.337, 7.1, (1.80518, 25.5)),
        (-233.29, 2.5, None),
        (-64.471, 1.1, (1.83481, 42.7)),  # 15
        (221.827, d16, None),
        (188.65, 6.4, (1.8042, 46.5)),
        (-74.39, 0.2, None),
        (200.572, 7.8, (1.497, 81.6)),
        (-51.664, 1.3, (1.84666, 23.8)),  # 20
        (-113.738, d21, None),
        (-88.301, 1.5, (1.65412, 39.6)),
        (735.519, d23, None),
        (INF, 1.2, None),  # 24: stop
        (33.382, 7.8, (1.59282, 68.6)),  # 25
        (-442.682, 0.4, None),
        (34.135, 4.2, (1.435, 95)),
        (68.371, 2.2, None),
        (-227.525, 1.3, (1.7725, 49.6)),
        (34.854, 14.9, None),  # 30
        (78.662, 6.4, (1.59282, 68.6)),
        (-78.662, 13.2, None),
        (-27.032, 1.3, (1.8042, 46.5)),
        (-65.193, 0.2, None),
        (-157.501, 3.6, (1.90366, 31.3)),  # 35
        (-69.337, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798122B2/table-19")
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
