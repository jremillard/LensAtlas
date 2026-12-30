"""Zoom lens, 13 elements, 18.1 to 35 mm, f/2.8 to 3.5. Optiland 0.7.1.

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
    1: (6.46429, 2.506, 23.034, 36.876226),
    2: (8.09677, 4.935, 9.38, 46.310783),
    3: (10.0, 1.5, 3.607, 58.251354),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (93.0056, 4.7561, 1.83481),  # 1
        (175.9624, 0.1, None),
        (38.3566, 1.7, 1.7865),
        (20.9081, 7.6423, None),
        (39.3769, 1.7, 1.883),  # 5
        (20.4097, 2.4594, None),
        (26.3856, 2.1099, 1.56883),
        (26.2092, d8, None),
        (37.1111, 1.7, 1.6968),
        (22.0713, 3.5133, None),  # 10
        (453.9855, 1.7, 1.72916),
        (41.3121, 1.9821, None),
        (27.0662, 2.9122, 1.72151),
        (104.578, d14, None),
        (INF, 1.0, None),  # 15
        (160.94, 2.6725, 1.651),
        (-53.9781, 0.1, None),
        (22.7165, 8.7735, 1.57444),
        (-72.5208, 1.4304, None),
        (-34.7058, 7.5001, 1.874),  # 20
        (30.1152, 1.5034, None),
        (INF, 3.0262, 1.56907),
        (-25.3684, 0.1, None),
        (523.0739, 5.102, 1.617),
        (-17.4575, 1.2, 1.834),  # 25
        (-29.9669, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5386320A/embodiment-3")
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
lens = build(table, epd=epd, angle=51.15)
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
