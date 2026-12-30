"""Zoom lens, 19 elements, 72 to 390 mm, f/4.52 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22

POSITIONS = {  # entrance pupil diameter, d5, d13, d18, d21, d28, d31
    1: (15.9292, 2.0, 25.107, 6.466, 29.312, 32.947, 62.005803),
    2: (37.4532, 48.459, 13.069, 18.504, 12.12, 32.202, 79.938226),
    3: (67.474, 67.0, 2.0, 29.573, 2.428, 30.353, 91.472969),
}


def rows(d5, d13, d18, d21, d28, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (235.129, 2.0, 1.883),  # 1
        (85.937, 10.435, 1.49782),
        (-492.987, 0.1, None),
        (81.734, 9.789, 1.49782),
        (-2477.191, d5, None),  # 5
        (94.48, 3.279, 1.79504),
        (-1045.056, 2.0, 1.59319),
        (57.468, 3.373, None),
        (-137.861, 3.251, 1.79504),
        (-48.07, 2.0, 1.59319),  # 10
        (69.776, 3.889, None),
        (-56.313, 1.8, 1.7725),
        (135.256, d13, None),
        (220.803, 5.1, 1.59319),
        (-51.295, 0.1, None),  # 15
        (48.045, 5.38, 1.59319),
        (-156.768, 2.0, 1.90366),
        (209.257, d18, None),
        (-51.77, 1.5, 1.72916),
        (41.489, 3.613, 1.801),  # 20
        (331.492, d21, None),
        (INF, 2.0, None),
        (86.564, 2.0, 1.883),
        (47.702, 5.771, 1.51742),
        (-52.61, 0.1, None),  # 25
        (60.874, 4.753, 1.49782),
        (-65.98, 2.0, 1.84666),
        (-423.943, d28, None),
        (43.795, 3.743, 1.7552),
        (-80.63, 1.5, 1.883),  # 30
        (36.787, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10459207B2/example-3")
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
lens = build(table, epd=epd, angle=17.0)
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
