"""US6744570B1/library-a: miniature camera lens with plastic aspheres, f/4. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from scipy.optimize import brentq

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
D = WAVES[1]
FIELDS = (0, 20, 30)
TOP = 33.0  # field angle above the printed image height

ROWS = [  # radius, thickness, (index, Abbe number), K, A4 to A10
    (3.548, 1.161, (1.58913, 61.28), -0.22437, 2.5359e-03, 4.2096e-04, 1.2178e-05, 8.8312e-06),
    (16.802, 0.593, None, 15, 6.0134e-03, -1.2266e-03, 5.8101e-04, -1.1992e-04),
    (INF, 1.343, None),  # stop
    (-3.817, 1.377, (1.53048, 55.72), 1, -2.3442e-02, -7.8672e-03, 7.5751e-03, -3.5641e-04),
    (-1.576, 0.447, None, -0.73308, -3.8537e-03, 6.4572e-04, -2.0007e-04, 4.8166e-04),
    (-2.73, 1.686, (1.5834, 30.23), -0.980356, -2.0508e-02, 5.8512e-03, -4.3953e-05, -1.12e-04),
    (-4.28, 0.1, None),
    (-5.779, 0.833, (1.53048, 55.72)),
    (5.219, 0.5, None, -3.4561, -1.4117e-02, 6.5211e-04, -1.1832e-05, -5.6001e-07),
    (INF, 0.7, (1.5168, 64.2)),
    (INF, 0.5437663997, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=11, stop=3, angles=FIELDS):
    lens = Optic("US6744570B1/library-a")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass, *shape = ROWS[number - 1]
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("imageFNO", 4)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == D)
    return lens


lens = build()
f = value(lens.paraxial.f2())
f1 = value(build(1, 2, stop=1).paraxial.f2())
f3 = value(build(6, 7, stop=6).paraxial.f2())
# The rear lens unit is everything behind the stop: lenses 2 to 4.
f_rear = value(build(4, 9, stop=4).paraxial.f2())

chief = build(angles=(0, TOP))
chief.ray_tracer.set_aiming("robust")


def height(angle):
    return abs(value(chief.trace_generic(0, angle / TOP, 0, 0, D).y))


# Distortion against the chief ray at a very small angle, scaled by the tangent.
small = 1e-3
scale = height(small) / math.tan(math.radians(small))
angle = brentq(lambda a: height(a) - 4.4, 20, TOP)
out = {
    "f": f,
    "f_f1": f / f1,
    "f_fr": f / f_rear,
    "t4_f": ROWS[7][1] / f,
    "f_f3": abs(f / f3),
    "dist": 100 * (4.4 / (scale * math.tan(math.radians(angle))) - 1),
}
print(json.dumps(out))
