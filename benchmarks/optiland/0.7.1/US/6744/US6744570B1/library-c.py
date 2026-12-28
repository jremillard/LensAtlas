"""US6744570B1/library-c: miniature camera lens with plastic aspheres, f/4. Optiland 0.7.1."""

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
TOP = 32.3  # field angle above the printed image height; Optiland loses the ray from 32.4 on

ROWS = [  # radius, thickness, (index, Abbe number), K, A4 to A10
    (3.658, 1.456, (1.48749, 70.44), -0.285, 2.8518e-03, -1.7675e-04, 1.4775e-04, -1.8376e-05),
    (73.204, 0.709, None, -17, 6.3737e-03, -1.2019e-03, 1.1025e-04, -1.4631e-05),
    (INF, 1.347, None),  # stop
    (-3.303, 1.559, (1.53048, 55.72), 0.7392, -1.9887e-02, -1.8654e-02, 1.0823e-02, -9.8268e-04),
    (-1.519, 0.1, None, -0.74159, -4.1793e-04, -2.0223e-04, -3.3463e-04, 2.3695e-04),
    (-5.135, 1.559, (1.5834, 30.23), -1, -1.4443e-02, 3.9292e-03, -4.6118e-05, -7.7163e-05),
    (-8.75, 0.2, None),
    (-7.043, 1.264, (1.53048, 55.72), 0, 3.9723e-04, 2.8397e-04, 1.8192e-06, -4.5178e-07),
    (3.768, 0.5, None, -6.5782, -1.1687e-02, 7.6776e-04, -4.9279e-05, 1.3179e-06),
    (INF, 0.7, (1.5168, 64.2)),
    (INF, 0.5571648584, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=11, stop=3, angles=FIELDS):
    lens = Optic("US6744570B1/library-c")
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


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for angle in FIELDS:
        for wave in WAVES:
            rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build()
y, u = lens.paraxial.marginal_ray()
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
    "zemax_f": abs(f),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
