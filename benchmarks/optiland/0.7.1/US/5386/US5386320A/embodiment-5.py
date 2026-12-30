"""Zoom lens, 13 elements, 21.1 to 35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d14, d26
    1: (7.53571, 1.5, 20.865, 36.989614),
    2: (9.67857, 4.057, 10.535, 44.749402),
    3: (12.5, 1.5, 4.541, 53.302922),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (111.8232, 3.8, 1.883),  # 1
        (265.0478, 0.1, None),
        (54.3252, 1.7, 1.7865),
        (22.1085, 6.0262, None),
        (61.9112, 1.7, 1.863),  # 5
        (35.2817, 0.6585, None),
        (42.8591, 2.9168, 1.56907),
        (143.3148, d8, None),
        (69.7418, 1.7, 1.6968),
        (19.3825, 3.8734, None),  # 10
        (266.1766, 1.7, 1.755),
        (46.0754, 2.4958, None),
        (29.5014, 6.681, 1.74),
        (116.9584, d14, None),
        (INF, 1.0, None),  # 15
        (191.239, 3.0844, 1.6583),
        (-52.9695, 0.1, None),
        (21.2825, 8.4805, 1.58313),
        (-85.0492, 1.4981, None),
        (-43.4697, 7.5, 1.874),  # 20
        (24.8478, 1.9769, None),
        (148.0842, 3.4843, 1.603),
        (-28.2615, 0.1, None),
        (783.6786, 4.6057, 1.60311),
        (-19.1652, 1.2, 1.834),  # 25
        (-37.8748, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5386320A/embodiment-5")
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
lens = build(table, epd=epd, angle=46.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
