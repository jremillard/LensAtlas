"""US8767320B2/table-1: five-element wide-angle endoscope lens, near object. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
OBJECT_DISTANCE = 13.2
HALF_FIELD = 72.2
EPD = 1.179 / 5.7

ROWS = [  # radius, thickness, (index, Abbe number) or None
    (INF, 0.619, (1.883, 40.8)),
    (0.682, 0.199, None),
    (1.61, 0.724, (1.84666, 23.8)),
    (INF, 0.0, None),
    (INF, 0.086, None),
    (-3.174, 0.769, (1.883, 40.8)),
    (-1.13, 0.246, None),
    (14.325, 0.286, (1.92286, 18.9)),
    (1.585, 1.838, (1.7725, 49.6)),
    (-2.53, 1.002, None),
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance):
    lens = Optic("US8767320B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 5,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(OBJECT_DISTANCE).paraxial.f2())}

# The chief ray leaves the object at the half field angle. Optiland places the point of a near
# object with the paraxial entrance pupil, and the real chief ray from there has another angle.
# So the ray is traced with the object at infinity: at this angle only one ray meets the center
# of the stop.
lens = build(INF)
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
