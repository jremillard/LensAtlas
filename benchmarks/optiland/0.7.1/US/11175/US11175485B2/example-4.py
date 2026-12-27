"""US11175485B2/example-4: zoom lens, 19 elements, 72.1 to 292 mm, f/4.48 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d13, d25, d29, d35
    1: (72.1, 4.48, 16.97, 5.892, 30.0, 2.212, 21.306, 39.121994),
    2: (100.0, 4.85, None, 20.953, 22.752, 3.707, 19.811, 46.367984),
    3: (292.0, 5.87, None, 61.502, 2.0, 3.9, 19.618, 67.118803),
}


def rows(d5, d13, d25, d29, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (109.5099, 4.6, (1.48749, 70.32)),  # 1
        (INF, 0.2, None),
        (101.8486, 1.8, (1.62004, 36.4)),
        (49.8873, 7.2, (1.497, 81.61)),
        (403.013, d5, None),  # 5
        (166.1577, 1.7, (1.6968, 55.52)),
        (31.1882, 3.953, None),
        (32.0256, 5.5, (1.78472, 25.64)),
        (-139.5816, 1.553, None),
        (-767.2482, 1.3, (1.7725, 49.62)),  # 10
        (33.9202, 4.3, None),
        (-32.8351, 1.2, (1.85026, 32.35)),
        (-256.2484, d13, None),
        (69.5902, 1.2, (1.801, 34.92)),
        (29.9877, 5.9, (1.64, 60.19)),  # 15
        (-70.0411, 1.5, None),
        (36.2271, 6.0, (1.48749, 70.32)),
        (-39.9358, 1.3, (1.8061, 40.97)),
        (820.8027, 2.7, None),
        (INF, 14.092, None),  # 20: stop
        (427.1813, 1.2, (1.834, 37.18)),
        (31.7606, 4.8, (1.5168, 63.88)),
        (-89.4727, 0.2, None),
        (73.5865, 2.8, (1.801, 34.92)),
        (-110.0493, d25, None),  # 25
        (-83.7398, 2.2, (1.80518, 25.45)),
        (-42.9999, 6.5, None),
        (-36.8594, 1.0, (1.7725, 49.62)),
        (73.0622, d29, None),
        (-26.0662, 1.4, (1.62004, 36.4)),  # 30
        (-40.4068, 0.2, None),
        (143.0444, 3.035, (1.67003, 47.14)),
        (-220.8402, 0.2, None),
        (100.433, 2.145, (1.79002, 47.32)),
        (170.3325, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11175485B2/example-4")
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
