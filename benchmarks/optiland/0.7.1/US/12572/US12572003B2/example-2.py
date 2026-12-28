"""US12572003B2/example-2: zoom lens, 28 elements, 14 to 560 mm, f/2.8 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, half field, d14, d24, d29, d31
    1: (14.0, 2.8, 21.45, 1.68, 90.41, 26.15, 15.22),
    2: (88.54, 2.8, 3.55, 87.59, 11.68, 31.09, 3.1),
    3: (560.0, 5.1, 0.56, 114.17, 8.79, 1.94, 8.55),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    24: (0.0, 2.82395e-06, -1.39031e-05, -7.46597e-09, 1.23886e-09, -9.43023e-10, 9.99239e-11, 0.0, -2.79043e-13, 0.0, 5.2665e-16),
    30: (-5.07198, 0.0, 9.50981e-07, 0.0, -1.46718e-09, 0.0, 4.78513e-13, 0.0, 3.76242e-15, 0.0, -6.56234e-18),
}  # fmt: skip


def rows(d14, d24, d29, d31):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (205.86, 3.0, (1.755, 52.3)),  # 1
        (141.11, 3.38, None),
        (162.2, 13.67, (1.43387, 95.1)),
        (-696.139, 0.47, None),
        (-8368.031, 3.0, (1.755, 52.3)),  # 5
        (149.934, 1.25, None),
        (143.299, 12.75, (1.43387, 95.1)),
        (-24298.691, 13.35, None),
        (179.863, 8.89, (1.43387, 95.1)),
        (1161.166, 0.2, None),  # 10
        (164.642, 11.77, (1.43387, 95.1)),
        (-1365.806, 0.48, None),
        (114.265, 6.27, (1.43387, 95.1)),
        (181.786, d14, None),
        (176.724, 1.4, (1.6993, 51.1)),  # 15
        (35.603, 1.89, None),
        (44.882, 12.04, (1.6131, 44.4)),
        (-38.744, 1.3, (1.59522, 67.7)),
        (23.172, 5.01, None),
        (53.667, 1.3, (1.63858, 55.2)),  # 20
        (30.893, 6.45, (1.673, 38.3)),
        (-112.312, 2.91, None),
        (-33.25, 1.2, (1.59522, 67.7)),
        (89.826, d24, None),
        (-244.613, 1.0, (1.6993, 51.1)),  # 25
        (26.463, 3.02, (1.74951, 35.3)),
        (148.787, 2.45, None),
        (-41.792, 1.0, (1.59522, 67.7)),
        (442.162, d29, None),
        (52.312, 6.45, (1.59522, 67.7)),  # 30
        (-83.486, d31, None),
        (INF, 0.3, None),  # 32: stop
        (65.297, 3.55, (1.43875, 94.9)),
        (-248.716, 0.2, None),
        (176.843, 5.81, (1.43875, 94.9)),  # 35
        (-43.462, 1.3, (1.64, 60.1)),
        (-134.169, 0.2, None),
        (72.5, 1.3, (1.64, 60.1)),
        (29.388, 33.97, None),
        (21.422, 7.08, (1.43875, 94.9)),  # 40
        (-52.222, 0.2, None),
        (45.862, 6.15, (1.43875, 94.9)),
        (-22.593, 1.2, (1.6516, 58.5)),
        (15.929, 2.15, None),
        (22.421, 4.13, (1.51633, 64.1)),  # 45
        (-34.989, 1.2, (2.001, 29.1)),
        (42.073, 7.53, None),
        (47.198, 4.7, (1.78472, 25.7)),
        (-74.967, 1.2, (1.8592, 33)),
        (-60.279, 4.87, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, 7.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572003B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
