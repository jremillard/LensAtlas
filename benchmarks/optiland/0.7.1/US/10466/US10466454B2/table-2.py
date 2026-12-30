"""Zoom lens, 12 elements, 18.5 to 53.5 mm, f/3.61 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d3, d11, d23
    1: (5.13034, 1.003, 12.973, 17.339834),
    2: (7.35126, 12.242, 5.166, 26.468904),
    3: (9.31569, 19.287, 1.0, 36.022075),
}


def rows(d3, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (45.608, 1.8, 1.84666),  # 1
        (33.721, 6.519, 1.59319),
        (45648.551, d3, None),
        (45.31, 1.5, 1.85026),
        (11.154, 5.514, None),  # 5
        (-66.392, 1.0, 1.83481),
        (28.177, 0.2, None),
        (19.025, 4.19, 1.84666),
        (-36.189, 0.897, None),
        (-20.633, 1.0, 1.83481),  # 10
        (-125.484, d11, None),
        (-244.725, 1.512, 1.83481),
        (-35.967, 3.717, None),
        (INF, 2.0, None),
        (11.692, 7.246, 1.49782),  # 15
        (-15.635, 0.8, 1.84666),
        (-55.007, 2.028, None),
        (119.072, 0.8, 1.6968),
        (30.792, 1.886, None),
        (46.232, 7.366, 1.801),  # 20
        (-29.295, 2.129, None),
        (-9.299, 1.0, 1.90265),
        (-17.109, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10466454B2/table-2")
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
lens = build(table, epd=epd, angle=38.474)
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
