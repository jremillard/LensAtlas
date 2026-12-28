"""US8736969B2/embodiment-1: zoom lens, 23 elements, 10 to 399.99 mm, f/2.2 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d25
    1: (10.0, 2.2, 28.81, 0.63, 94.99, 27.08, 0.1),
    2: (399.99, 3.8, 0.79, 91.94, 16.82, 1.96, 12.08),
}


def rows(d10, d18, d21, d25):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-1166.816, 3.0, (1.83481, 42.7)),  # 1
        (166.342, 0.83, None),
        (170.369, 15.49, (1.43387, 95.1)),
        (-292.041, 6.9, None),
        (173.555, 13.91, (1.43387, 95.1)),  # 5
        (-514.293, 0.2, None),
        (126.682, 12.64, (1.43387, 95.1)),
        (1169.451, 0.2, None),
        (93.913, 10.85, (1.43387, 95.1)),
        (222.567, d10, None),  # 10
        (192.986, 1.0, (1.883, 40.8)),
        (27.675, 6.82, None),
        (-47.818, 0.9, (1.816, 46.6)),
        (55.821, 2.07, None),
        (90.02, 5.71, (1.80809, 22.8)),  # 15
        (-46.847, 0.28, None),
        (-66.47, 1.1, (1.816, 46.6)),
        (-572.2, d18, None),
        (-48.99, 1.3, (1.717, 47.9)),
        (41.188, 3.0, (1.84649, 23.9)),  # 20
        (236.835, d21, None),
        (270.872, 5.11, (1.62041, 60.3)),
        (-53.865, 0.1, None),
        (205.65, 4.22, (1.51633, 64.1)),
        (-86.017, d25, None),  # 25
        (INF, 1.52, None),  # 26: stop
        (50.115, 4.25, (1.48749, 70.2)),
        (475.071, 1.3, (1.6398, 34.5)),
        (129.801, 2.99, None),
        (38.064, 8.54, (1.48749, 70.2)),  # 30
        (-44.223, 1.5, (1.883, 40.8)),
        (32.794, 50.0, None),
        (-112.761, 3.6, (1.48749, 70.2)),
        (-34.148, 2.0, None),
        (100.011, 1.2, (1.7859, 44.2)),  # 35
        (28.006, 5.79, (1.51742, 52.4)),
        (-77.193, 0.26, None),
        (54.367, 5.43, (1.51742, 52.4)),
        (-50.521, 1.2, (1.83481, 42.7)),
        (63.496, 1.6, None),  # 40
        (86.922, 4.01, (1.48749, 70.2)),
        (-52.503, 3.8, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.88, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736969B2/embodiment-1")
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
