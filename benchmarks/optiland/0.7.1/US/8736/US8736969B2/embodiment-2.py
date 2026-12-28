"""US8736969B2/embodiment-2: zoom lens, 23 elements, 10 to 400 mm, f/2.2 to 3.8. Optiland 0.7.1.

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
    1: (10.0, 2.2, 28.81, 0.65, 98.29, 25.66, 0.1),
    2: (400.0, 3.8, 0.79, 91.76, 10.83, 2.1, 20.0),
}


def rows(d10, d18, d21, d25):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-1060.599, 3.0, (1.83481, 42.7)),  # 1
        (159.61, 0.87, None),
        (162.914, 15.24, (1.43387, 95.1)),
        (-317.432, 6.94, None),
        (175.147, 14.72, (1.43387, 95.1)),  # 5
        (-405.326, 0.2, None),
        (132.722, 12.06, (1.43387, 95.1)),
        (1140.133, 0.2, None),
        (92.964, 11.22, (1.43387, 95.1)),
        (240.585, d10, None),  # 10
        (172.793, 1.0, (1.883, 40.8)),
        (29.358, 6.03, None),
        (-69.746, 0.9, (1.816, 46.6)),
        (45.327, 1.21, None),
        (68.856, 5.41, (1.80809, 22.8)),  # 15
        (-49.29, 0.19, None),
        (-48.523, 1.1, (1.816, 46.6)),
        (-572.2, d18, None),
        (-50.704, 1.3, (1.717, 47.9)),
        (35.266, 3.07, (1.84649, 23.9)),  # 20
        (184.392, d21, None),
        (385.895, 5.34, (1.62041, 60.3)),
        (-46.412, 0.1, None),
        (125.973, 5.38, (1.497, 81.5)),
        (-149.518, d25, None),  # 25
        (INF, 0.1, None),  # 26: stop
        (48.263, 3.85, (1.48749, 70.2)),
        (262.06, 1.3, (1.6398, 34.5)),
        (109.441, 2.99, None),
        (39.326, 8.48, (1.48749, 70.2)),  # 30
        (-44.433, 1.5, (1.883, 40.8)),
        (35.012, 50.0, None),
        (-132.306, 3.56, (1.48749, 70.2)),
        (-35.583, 1.56, None),
        (85.061, 1.2, (1.7859, 44.2)),  # 35
        (28.578, 5.55, (1.51742, 52.4)),
        (-86.513, 0.66, None),
        (53.8, 5.21, (1.51742, 52.4)),
        (-43.661, 1.2, (1.83481, 42.7)),
        (58.426, 1.98, None),  # 40
        (98.989, 4.05, (1.48749, 70.2)),
        (-44.946, 3.8, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 8.0, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736969B2/embodiment-2")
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
