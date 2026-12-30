"""Zoom lens, 20 elements, 25.56 to 340.48 mm, f/3.5 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d22, d29, d35
    1: (7.30286, 2.1, 34.279, 1.979, 8.341, 3.378, 38.913402),
    2: (19.6235, 47.6, 11.9, 5.518, 4.802, 9.165, 55.510374),
    3: (58.7034, 82.54, 2.0, 7.868, 2.453, 1.387, 73.179767),
}


def rows(d5, d13, d19, d22, d29, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (189.695, 2.8, 1.834),  # 1
        (72.783, 10.172, 1.43875),
        (-417.015, 0.15, None),
        (70.342, 8.5, 1.60311),
        (581.514, d5, None),  # 5
        (37.734, 1.3, 1.834),
        (21.038, 5.76, None),
        (180.879, 1.3, 1.8061),
        (16.218, 5.666, 1.78472),
        (59.117, 5.345, None),  # 10
        (-24.171, 1.1, 1.7725),
        (59.022, 2.758, 1.80518),
        (-81.361, d13, None),
        (INF, 1.0, None),
        (33.43, 3.595, 1.62299),  # 15
        (-69.681, 0.1, None),
        (48.82, 4.076, 1.48749),
        (-28.68, 1.1, 1.80518),
        (-117.135, d19, None),
        (-35.61, 1.2, 1.713),  # 20
        (22.013, 2.531, 1.78472),
        (61.547, d22, None),
        (292.354, 3.881, 1.48749),
        (-24.161, 0.128, None),
        (71.587, 2.777, 1.618),  # 25
        (-97.019, 0.241, None),
        (29.206, 5.216, 1.497),
        (-25.222, 1.2, 1.801),
        (102.342, d29, None),
        (-162.18, 1.2, 1.8061),  # 30
        (37.125, 3.022, None),
        (-304.686, 1.2, 1.7725),
        (32.428, 0.1, None),
        (29.709, 3.457, 1.74077),
        (-82.392, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7961402B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=30.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
