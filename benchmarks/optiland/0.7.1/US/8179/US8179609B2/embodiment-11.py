"""US8179609B2/embodiment-11: zoom lens, 20 elements, 8 to 135.98 mm, f/1.8 to 2.16. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d10, d17, d20, d24, d39
    1: (8.0, 1.8, 34.51, 0.63, 52.83, 3.03, 8.87, 7.588656),
    2: (18.57, 1.8, 16.5, 21.21, 19.67, 9.21, 15.28, 7.581509),
    3: (135.98, 2.16, 2.32, 45.11, 8.78, 1.81, 9.65, 7.612963),
}


def rows(d10, d17, d20, d24, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (-229.715, 2.2, (1.7847, 26.3)),  # 1
        (143.018, 5.84, None),
        (336.057, 8.24, (1.43387, 95.1)),
        (-162.654, 0.4, None),
        (178.667, 7.47, (1.43387, 95.1)),  # 5
        (-243.453, 0.58, None),
        (103.048, 9.34, (1.5924, 68.3)),
        (-339.325, 0.15, None),
        (52.817, 6.18, (1.7725, 49.6)),
        (93.78, d10, None),  # 10
        (57.472, 0.9, (1.883, 40.8)),
        (13.431, 6.43, None),
        (-38.436, 6.18, (1.80809, 22.8)),
        (-11.763, 0.7, (1.883, 40.8)),
        (91.12, 0.2, None),  # 15
        (29.05, 2.13, (1.6668, 33)),
        (65.469, d17, None),
        (-34.154, 0.7, (1.757, 47.8)),
        (60.542, 2.31, (1.84649, 23.9)),
        (-2958.315, d20, None),  # 20
        (-170.12, 3.2, (1.63854, 55.4)),
        (-37.553, 0.15, None),
        (83.755, 3.42, (1.51633, 64.1)),
        (-105.15, d24, None),
        (INF, 1.8, None),  # 25: stop
        (47.805, 6.42, (1.51742, 52.4)),
        (-42.424, 0.9, (1.83481, 42.7)),
        (-344.048, 32.4, None),
        (295.423, 0.8, (1.801, 35)),
        (21.068, 6.87, (1.51823, 58.9)),  # 30
        (-59.875, 0.15, None),
        (113.087, 6.24, (1.497, 81.5)),
        (-21.414, 0.9, (1.883, 40.8)),
        (-82.994, 0.86, None),
        (84.592, 5.0, (1.54814, 45.8)),  # 35
        (-29.969, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-11")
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
