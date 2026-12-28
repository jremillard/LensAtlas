"""US8908298B2/table-15: zoom lens, 20 elements, 25.7 to 339.9 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d29, d35
    1: (25.7, 3.6, 29.9, 2.0, 33.533, 2.047, 10.915, 2.847, 37.997944),
    2: (99.99, 6.1, 8.0, 29.355, 6.282, 8.248, 4.713, 16.991, 51.102362),
    3: (339.9, 6.0, 2.4, 67.365, 2.0, 10.834, 2.127, 3.131, 69.249624),
}


def rows(d5, d13, d19, d22, d29, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (118.988, 2.0, (1.835, 41.9)),  # 1
        (57.018, 11.722, (1.43875, 95)),
        (-597.649, 0.15, None),
        (54.077, 9.256, (1.4875, 70.3)),
        (531.951, d5, None),  # 5
        (82.372, 1.3, (1.834, 37.2)),
        (24.382, 4.224, None),
        (242.052, 1.3, (1.83099, 43.1)),
        (16.678, 6.345, (1.7279, 27.7)),
        (122.684, 9.963, None),  # 10
        (-29.97, 1.1, (1.79211, 47.5)),
        (33.873, 3.422, (1.80518, 25.4)),
        (-126.962, d13, None),
        (INF, 1.0, None),  # 14: stop
        (40.154, 4.265, (1.59922, 66.1)),  # 15
        (-47.572, 0.1, None),
        (41.055, 5.179, (1.48749, 70.2)),
        (-27.672, 1.1, (1.80518, 25.4)),
        (-218.183, d19, None),
        (-44.94, 1.2, (1.713, 53.9)),  # 20
        (18.383, 3.371, (1.78472, 25.7)),
        (74.758, d22, None),
        (304.063, 3.691, (1.48749, 70.2)),
        (-28.063, 0.1, None),
        (78.753, 2.782, (1.618, 63.4)),  # 25
        (-94.797, 0.1, None),
        (32.357, 5.113, (1.497, 81.6)),
        (-25.875, 1.2, (1.80105, 31.4)),
        (137.934, d29, None),
        (-162.978, 1.2, (1.8061, 33.3)),  # 30
        (38.842, 5.242, None),
        (-367.568, 1.2, (1.7725, 49.6)),
        (30.949, 0.1, None),
        (30.539, 2.935, (1.80266, 25.3)),
        (-224.458, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908298B2/table-15")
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
