"""US7796344B2/example-4: zoom lens, 13 elements, 41.211 to 193.733 mm, f/3.73 to 7.18. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d21, d23
    1: (41.211, 3.73123, 16.2431, 4.0, 29.1704, 9.5265, 26.3617, 3.0),
    2: (89.3336, 4.26565, None, 37.0408, 12.4, 9.5266, 17.1321, 12.5469),
    3: (193.7326, 7.17771, None, 46.5472, 1.4999, 9.5269, 1.6, 56.8386),
}


def rows(d5, d11, d17, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (79.5908, 1.5, (1.878, 38.2)),  # 1
        (46.5943, 5.4597, (1.497, 81.6)),
        (155.0195, 0.1936, None),
        (43.4463, 6.1136, (1.497, 81.6)),
        (211.4501, d5, None),  # 5
        (-64.0596, 0.9, (1.7567, 36.3)),
        (22.895, 2.8977, (1.82114, 24.1)),
        (249.9292, 1.0, None),
        (-340.8329, 1.1337, (1.7567, 36.3)),
        (25.3254, 2.1077, (1.84666, 23.8)),  # 10
        (68.8291, d11, None),
        (INF, 1.4, None),  # 12: stop
        (2150.0734, 1.4435, (1.5938, 61.4)),
        (-69.2945, 0.101, None),
        (48.2019, 2.2998, (1.5254, 70.5)),  # 15
        (-30.6398, 0.75, (1.83918, 23.9)),
        (-94.6695, d17, None),
        (234.4311, 1.5758, (1.497, 81.6)),
        (-113.3795, 10.2084, None),
        (117.935, 1.742, (1.71852, 33.5)),  # 20
        (-186.9762, d21, None),
        (-49.7205, 0.7743, (1.497, 81.4)),
        (35.465, d23, None),
        (INF, 4.1999, (1.5168, 64.2)),
        (INF, 0.968, None),  # 25
        (INF, 0.0, None),
        (INF, 0.05779, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7796344B2/example-4")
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
