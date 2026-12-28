"""US10078202B2/data-4: zoom lens, 21 elements, 70.98 to 283.59 mm, f/4.03 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d2, d8, d16, d21, d26, d31, d38
    1: (70.98, 4.03, 16.95, 7.02, 4.0, 29.56, 11.03, 19.52, 12.33, 39.85),
    2: (141.89, 5.12, 8.67, 20.8, 16.8, 15.29, 6.98, 25.16, 4.2, 68.99),
    3: (283.59, 5.8, 4.36, 20.44, 33.97, 2.0, 5.28, 29.64, 4.02, 81.04),
}


def rows(d2, d8, d16, d21, d26, d31, d38):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (254.819, 4.56, (1.48749, 70.2)),  # 1
        (2500.885, d2, None),
        (332.224, 3.0, (1.8061, 33.3)),
        (82.483, 0.57, None),
        (91.032, 9.08, (1.497, 81.5)),  # 5
        (-228.274, 0.15, None),
        (72.374, 9.2, (1.497, 81.5)),
        (-432.92, d8, None),
        (-103.704, 4.44, (1.90366, 31.3)),
        (-38.888, 2.0, (1.6516, 58.5)),  # 10
        (40.844, 2.45, None),
        (428.327, 2.0, (1.6516, 58.5)),
        (25.41, 5.4, (1.90366, 31.3)),
        (236.606, 2.45, None),
        (-43.184, 2.0, (1.83481, 42.7)),  # 15
        (131.306, d16, None),
        (650.491, 3.23, (1.59282, 68.6)),
        (-91.558, 0.15, None),
        (72.46, 2.0, (1.90366, 31.3)),
        (36.517, 6.08, (1.497, 81.5)),  # 20
        (-92.081, d21, None),
        (-68.057, 2.0, (1.84666, 23.8)),
        (-89.624, 0.15, None),
        (50.636, 5.06, (1.59282, 68.6)),
        (-178.508, 4.02, None),  # 25
        (INF, d26, None),  # 26: stop
        (84.033, 3.28, (1.8061, 33.3)),
        (-289.199, 1.57, (1.72916, 54.7)),
        (48.375, 1.89, None),
        (-481.106, 1.5, (1.6516, 58.5)),  # 30
        (121.273, d31, None),
        (158.707, 4.63, (1.51742, 52.4)),
        (-42.609, 0.94, None),
        (-36.715, 2.24, (1.8061, 33.3)),
        (-70.709, 8.22, None),  # 35
        (77.395, 8.93, (1.57501, 41.5)),
        (-30.76, 2.0, (1.883, 40.8)),
        (-397.965, d38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10078202B2/data-4")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
