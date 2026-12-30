"""Zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.62 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d20
    1: (4.55249, 24.44, 5.3, 3.74, 9.545046),
    2: (6.51769, 6.57, 10.52, 12.01, 9.526397),
    3: (7.34848, 2.05, 13.64, 17.71, 9.543511),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.01514e-05, 7.60272e-08, -8.33546e-10, 1.57294e-12),
    6: (0.0, -1.19935e-05, -7.39414e-08, 1.06814e-09, -8.74368e-12),
    13: (0.0, -9.48763e-05, -1.20944e-07, -3.50716e-08, 7.10609e-10),
    15: (0.0, -0.000133067, 2.79113e-06, -1.66578e-08, -3.03507e-11),
    16: (0.0, -9.59859e-05, 2.68605e-06, -2.60631e-08, 8.2491e-11),
}  # fmt: skip


def rows(d5, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (415.8197, 1.2, 1.83481),  # 1
        (13.9397, 0.2, 1.56093),
        (12.2524, 5.76, None),
        (23.3129, 2.5, 1.92286),
        (45.37, d5, None),  # 5
        (14.1993, 1.0, 1.83441),
        (8.4743, 3.3, 1.755),
        (69.9056, 1.5, None),
        (INF, 2.3, None),
        (12.4272, 0.7, 1.953747),  # 10
        (8.3425, 4.1, 1.496997),
        (-66.3702, 1.2, None),
        (25.4896, 0.9, 1.801387),
        (13.6978, d14, None),
        (-29.0995, 1.0, 1.801387),  # 15
        (117.1841, d16, None),
        (-116.7933, 3.27, 1.953747),
        (-36.3587, 0.5, None),
        (971.6152, 2.0, 1.953747),
        (-167.5953, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(table, epd=epd, angle=42.985)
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
