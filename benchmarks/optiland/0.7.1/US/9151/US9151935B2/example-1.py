"""US9151935B2/example-1: zoom lens, 24 elements, 205 to 389.98 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d8, d18, d25
    1: (205.0, 4.12, 6.02, 43.16, 25.58, 38.3),
    2: (298.89, 4.12, 4.14, 66.96, 14.05, 26.03),
    3: (389.98, 4.12, 3.18, 78.16, 3.1, 25.79),
}


def rows(d8, d18, d25):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (304.523, 8.18, (1.48749, 70.2)),  # 1
        (-995.27, 0.3, None),
        (299.608, 3.55, (1.8061, 33.3)),
        (127.056, 0.11, None),
        (127.916, 12.01, (1.43387, 95.1)),  # 5
        (3689.033, 0.6, None),
        (121.187, 11.07, (1.497, 81.5)),
        (940.122, d8, None),
        (156.683, 6.55, (1.90366, 31.3)),
        (-99.068, 2.3, (1.6968, 55.5)),  # 10
        (80.494, 3.13, None),
        (484.75, 2.1, (1.6968, 55.5)),
        (50.53, 5.44, (1.90366, 31.3)),
        (296.439, 2.13, None),
        (-162.586, 2.0, (1.83481, 42.7)),  # 15
        (90.078, 5.16, None),
        (-74.594, 1.95, (1.83481, 42.7)),
        (1002.741, d18, None),
        (-1011.591, 4.17, (1.497, 81.5)),
        (-102.784, 0.15, None),  # 20
        (166.682, 4.46, (1.497, 81.5)),
        (-252.883, 0.15, None),
        (82.478, 2.2, (1.90366, 31.3)),
        (53.249, 6.69, (1.497, 81.5)),
        (1002.511, d25, None),  # 25
        (-66.142, 2.0, (1.76182, 26.5)),
        (-97.821, 17.76, None),
        (100.873, 5.95, (1.59282, 68.6)),
        (-129.007, 4.26, None),
        (INF, 22.22, None),  # 30: stop
        (139.482, 3.17, (1.8061, 33.3)),
        (-139.482, 1.55, (1.51633, 64.1)),
        (58.064, 3.26, None),
        (-132.762, 1.5, (1.6516, 58.5)),
        (71.537, 3.7, None),  # 35
        (81.433, 4.06, (1.62299, 58.2)),
        (-120.683, 0.15, None),
        (171.142, 3.06, (1.62299, 58.2)),
        (-122.747, 1.1, None),
        (-65.336, 1.6, (1.8061, 33.3)),  # 40
        (425.477, 46.14, None),
        (66.116, 7.38, (1.57501, 41.5)),
        (-109.03, 2.0, (1.883, 40.8)),
        (374.168, 67.61, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9151935B2/example-1")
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
