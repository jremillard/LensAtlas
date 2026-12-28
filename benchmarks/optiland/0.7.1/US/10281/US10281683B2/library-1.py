"""US10281683B2/library-1: six-element phone lens, f = 4.51, f/1.68. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from scipy.optimize import brentq

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
D = WAVES[1]
FIELDS = (0, 20.25, 40.5)
TOP = 42.0  # field angle above the printed image height

L1 = L3 = L5 = L6 = (1.545, 56)
L2 = L4 = (1.661, 20.4)
FILTER = (1.517, 64.2)

ROWS = [  # radius, thickness, (index, Abbe number), K, A4 to A20
    (INF, 1, None),
    (INF, 0.4759, None),
    (INF, -0.4759, None),  # stop
    (2.2807, 0.7023, L1, 0, 1.400407e-04, -2.874932e-03, 8.591565e-03, -7.70953e-03, 3.398327e-03, -5.911396e-04),
    (6.4502, 0.4002, None, 0, -1.774044e-02, 1.114244e-02, -8.412104e-03, 3.928201e-03, -5.330747e-04, -2.233758e-04),
    (3.4806, 0.27, L2, 0, -1.047521e-01, -5.338767e-03, 1.266271e-02, -1.084964e-03, -1.347644e-03),
    (2.4649, 0.1633, None, 0, -7.172266e-02, -1.704263e-02, 3.367332e-02, -1.864968e-02, 3.007473e-03),
    (35.5203, 0.6987, L3, 0, 2.701418e-02, 7.438753e-03, -1.987469e-02, 2.191538e-02, -1.629381e-02, 4.906629e-03, -4.552064e-04),
    (-4.2925, 0.5979, None, 0, 4.510428e-03, 2.112762e-02, -3.90581e-02, 3.441951e-02, -1.654885e-02, 3.517169e-03, -2.179444e-04),
    (-2.0342, 0.36, L4, -9.513408, 9.526052e-03, -1.055262e-02, -1.127278e-02, 9.330208e-03, -1.927536e-03, -5.858296e-04, 1.388762e-04),
    (-2.9113, 0.05, None, 0, 2.752707e-02, -1.890998e-02, -4.949452e-03, 9.323745e-03, -3.476116e-03, 3.368697e-04, 2.721256e-05),
    (2.1215, 0.6038, L5, -1, -8.47198e-02, 5.117806e-02, -3.835797e-02, 1.155769e-02, 3.633475e-04, -1.21613e-03, 3.186663e-04, -3.377138e-05, 1.300412e-06),
    (3.9866, 0.6618, None, 0, -4.772999e-03, 1.163544e-02, -2.515107e-02, 1.405819e-02, -4.244921e-03, 7.638757e-04, -8.143673e-05, 4.773803e-06, -1.200065e-07),
    (4.7486, 0.5109, L6, -1, -1.822094e-01, 7.427701e-02, -2.684964e-02, 8.036824e-03, -1.60968e-03, 2.01343e-04, -1.513545e-05, 6.266069e-07, -1.098847e-08),
    (1.7799, 0.2311, None, -1, -1.83242e-01, 8.153634e-02, -2.991474e-02, 7.584544e-03, -1.250846e-03, 1.316853e-04, -8.548754e-06, 3.116102e-07, -4.866188e-09),
    (INF, 0.2, FILTER),
    (INF, 0.55, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=17, angles=FIELDS, stop=3):
    lens = Optic("US10281683B2/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(ROWS[first - 1 : last], start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i + first - 1 == stop,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", 2.68)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == D)
    return lens


lens = build()
f = value(lens.paraxial.f2())


def element(first):
    return value(build(first, first + 1, stop=first).paraxial.f2())


chief = build(angles=(0, TOP))
chief.ray_tracer.set_aiming("robust")


def height(angle):
    return abs(value(chief.trace_generic(0, angle / TOP, 0, 0, D).y))


# Distortion against the chief ray at a very small angle, scaled by the tangent.
small = 1e-3
scale = height(small) / math.tan(math.radians(small))
try:
    angle = brentq(lambda a: height(a) - 4.0, 30, TOP)
except ValueError:  # the chief ray is lost near this height
    angle = math.nan
dist = 100 * (4.0 / (scale * math.tan(math.radians(angle))) - 1)
print(json.dumps({"f": f, "f_f1": f / element(4), "f_f3": f / element(8), "dist": dist}))
