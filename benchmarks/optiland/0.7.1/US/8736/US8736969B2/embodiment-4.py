"""US8736969B2/embodiment-4: zoom lens, 23 elements, 10 to 400.02 mm, f/2.2 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d28
    1: (10.0, 2.2, 28.81, 0.66, 87.71, 31.45, 1.48),
    2: (400.02, 3.8, 0.79, 91.91, 19.19, 1.89, 8.32),
}


def rows(d10, d18, d21, d28):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-1225.539, 3.0, (1.83481, 42.7)),  # 1
        (165.517, 1.1, None),
        (173.193, 15.09, (1.43387, 95.1)),
        (-299.252, 6.88, None),
        (162.204, 15.24, (1.43387, 95.1)),  # 5
        (-441.043, 0.2, None),
        (127.481, 12.29, (1.43387, 95.1)),
        (976.944, 0.2, None),
        (91.332, 10.09, (1.43387, 95.1)),
        (191.653, d10, None),  # 10
        (166.661, 1.0, (1.883, 40.8)),
        (27.236, 6.81, None),
        (-48.075, 0.9, (1.816, 46.6)),
        (52.686, 1.59, None),
        (77.83, 5.71, (1.80809, 22.8)),  # 15
        (-48.026, 0.35, None),
        (-66.391, 1.1, (1.816, 46.6)),
        (-572.2, d18, None),
        (-50.175, 1.3, (1.717, 47.9)),
        (45.885, 2.74, (1.84649, 23.9)),  # 20
        (235.814, d21, None),
        (181.801, 5.05, (1.62041, 60.3)),
        (-59.656, 0.1, None),
        (115.764, 4.73, (1.51633, 64.1)),
        (-87.373, 0.12, None),  # 25
        (76.706, 3.2, (1.48749, 70.2)),
        (306.193, 1.3, (1.6398, 34.5)),
        (237.299, d28, None),
        (INF, 0.1, None),  # 29: stop
        (38.068, 8.99, (1.48749, 70.2)),  # 30
        (-43.209, 1.5, (1.883, 40.8)),
        (31.781, 50.0, None),
        (-110.294, 3.58, (1.48749, 70.2)),
        (-33.72, 2.0, None),
        (85.972, 1.2, (1.7859, 44.2)),  # 35
        (28.212, 5.97, (1.51742, 52.4)),
        (-74.786, 2.0, None),
        (55.429, 4.61, (1.51742, 52.4)),
        (-52.088, 1.2, (1.83481, 42.7)),
        (55.85, 1.58, None),  # 40
        (74.974, 3.71, (1.48749, 70.2)),
        (-61.862, 3.8, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 6.8, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736969B2/embodiment-4")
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
