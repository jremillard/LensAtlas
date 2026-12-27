"""US8339713B2/example-2: zoom lens, 17 elements, 55.36 to 293.95 mm, f/4.52 to 5.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d20, d23, d29
    1: (55.36, 4.52, 14.88, 3.6, 40.98, 16.69, 5.33, 39.510261),
    2: (132.0, 4.89, None, 42.65, 24.63, 17.27, 4.31, 45.480283),
    3: (293.95, 5.94, None, 55.15, 2.4, 19.53, 2.0, 65.127464),
}


def rows(d5, d10, d20, d23, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (276.3385, 4.4, (1.5168, 64.11)),  # 1
        (-276.3385, 0.2, None),
        (73.0686, 2.0, (1.78472, 25.68)),
        (50.9075, 8.2, (1.497, 81.54)),
        (827.6476, d5, None),  # 5
        (-234.1051, 1.2, (1.741, 52.67)),
        (20.2788, 3.86, (1.84666, 23.78)),
        (50.5632, 3.4, None),
        (-63.6972, 1.2, (1.804, 46.57)),
        (118.8876, d10, None),  # 10
        (INF, 1.8, None),  # 11: stop
        (59.3138, 3.1, (1.6968, 55.52)),
        (-353.1505, 0.2, None),
        (79.2036, 3.1, (1.6968, 55.52)),
        (-448.3938, 0.2, None),  # 15
        (46.2667, 4.8, (1.497, 81.54)),
        (-56.5477, 1.2, (1.90366, 31.27)),
        (48.0065, 0.2, None),
        (30.0405, 4.6, (1.54675, 64.19)),
        (-358.2365, d20, None),  # 20
        (370.5894, 1.28, (1.7725, 49.61)),
        (23.6184, 1.55, (2.00272, 18.16)),
        (30.8651, d23, None),
        (49.1161, 4.5, (1.64769, 33.8)),
        (-23.266, 1.0, (1.74397, 44.85)),  # 25
        (-60.2732, 3.22, None),
        (-22.9694, 4.0, (1.48749, 70.41)),
        (-15.4368, 2.0, (1.801, 34.96)),
        (-31.1919, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8339713B2/example-2")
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
