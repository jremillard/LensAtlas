"""US6016226A/library-1: 18-element microscope objective, f/0.8. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from scipy.optimize import brentq

INF = np.inf
D = 0.5875618
TOP = 4.5  # field angle above the printed image height

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.996, 2.37, (1.84666, 23.8)),
    (-2.359, 1.1, (1.72916, 54.7)),
    (4.68, 3.7, None),
    (-7, 3, (1.84666, 23.8)),
    (-3.654, 1, (1.72916, 54.7)),
    (50.143, 10.38, None),
    (-105.29, 4.4, (1.456, 90.3)),
    (-11.998, 0.5, None),  # stop
    (-190.02, 1, (1.7725, 49.6)),
    (17.926, 5.2, (1.456, 90.3)),
    (-33.12, 0.4, None),
    (87.434, 6, (1.497, 81.6)),
    (-15.994, 1.1, (1.804, 46.6)),
    (INF, 0.3, None),
    (21.737, 6.7, (1.456, 90.3)),
    (-73.71, 1.5, (1.7433, 49.2)),
    (18.6, 9.3, (1.456, 90.3)),
    (-30.654, 0.22, None),
    (41.109, 7.9, (1.456, 90.3)),
    (-24.465, 1.5, (1.6935, 53.3)),
    (421, 0.54, None),
    (128.56, 4.3, (1.497, 81.6)),
    (-43.495, 0.22, None),
    (39.71, 3.1, (1.456, 90.3)),
    (171.29, 0.22, None),
    (23.742, 3.1, (1.456, 90.3)),
    (44.992, 0.24, None),
    (16.498, 4, (1.755, 52.3)),
    (35.994, 14.80771882, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=29, stop=8):
    lens = Optic("US6016226A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass = ROWS[number - 1]
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", 1.2467)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=TOP)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build()
lens.ray_tracer.set_aiming("robust")


def height(angle):
    return abs(value(lens.trace_generic(0, angle / TOP, 0, 0, D).y))


y, u = lens.paraxial.marginal_ray()
# Distortion against the chief ray at a very small angle, scaled by the tangent.
small = 1e-3
scale = height(small) / math.tan(math.radians(small))
angle = brentq(lambda a: height(a) - 0.075, 0.5, TOP)
out = {
    "f": value(lens.paraxial.f2()),
    "f_1_6": value(build(1, 6, stop=1).paraxial.f2()),
    "wd": -value(y[-2]) / value(u[-2]),
    "dist": 100 * (0.075 / (scale * math.tan(math.radians(angle))) - 1),
}
print(json.dumps(out))
