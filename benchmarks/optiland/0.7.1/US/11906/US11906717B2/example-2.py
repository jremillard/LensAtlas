"""US11906717B2/example-2: zoom lens, 23 elements, 72.8 to 201.599 mm, f/4.66 to 5.91. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d23, d27, d31, d35
    1: (72.8, 4.65792, 16.7488, 3.2085, 26.2876, 9.5232, 3.0829, 13.0064, 23.63, 22.626093),
    2: (121.1461, 5.48858, None, 28.2116, 15.4682, 6.4236, 4.2635, 18.5212, 14.7212, 38.742072),
    3: (201.5992, 5.90664, None, 55.5839, 5.1335, 3.4488, 3.0829, 31.2739, 5.319, 49.814047),
}


def rows(d6, d12, d19, d23, d27, d31, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (188.898, 1.5, (1.90366, 31.3)),  # 1
        (92.9279, 0.2, None),
        (99.2523, 4.3565, (1.59283, 68.6)),
        (-1549.9745, 0.15, None),
        (75.9617, 4.4869, (1.497, 81.6)),  # 5
        (719.6012, d6, None),
        (-118.1542, 1.1, (1.58913, 61.3)),
        (64.2088, 1.0611, None),
        (INF, 1.0, (1.59349, 67)),
        (32.6799, 0.01, (1.56732, 42.8)),  # 10
        (32.6799, 2.3706, (1.84666, 23.8)),
        (67.8349, d12, None),
        (297.1008, 2.1044, (1.87071, 40.7)),
        (-62.621, 0.2, None),
        (32.2544, 3.9275, (1.497, 81.6)),  # 15
        (-44.0209, 0.01, (1.56732, 42.8)),
        (-44.0209, 1.0, (2.001, 29.1)),
        (279.7874, 3.0, None),
        (INF, d19, None),  # 19: stop
        (-762.0877, 0.8, (1.84666, 23.8)),  # 20
        (40.7673, 0.01, (1.56732, 42.8)),
        (40.7673, 2.8338, (1.8061, 33.3)),
        (-59.4697, d23, None),
        (984.4347, 2.4755, (1.86966, 20)),
        (-29.9408, 0.01, (1.56732, 42.8)),  # 25
        (-29.9408, 0.6, (1.8061, 33.3)),
        (29.0216, d27, None),
        (59.6857, 5.529, (1.65844, 50.9)),
        (-35.9628, 0.01, (1.56732, 42.8)),
        (-35.9628, 1.2, (1.92286, 20.9)),  # 30
        (-51.12, d31, None),
        (-66.8488, 3.2058, (1.85883, 30)),
        (-32.021, 0.01, (1.56732, 42.8)),
        (-32.021, 1.3, (1.8042, 46.5)),
        (125.4565, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906717B2/example-2")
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
