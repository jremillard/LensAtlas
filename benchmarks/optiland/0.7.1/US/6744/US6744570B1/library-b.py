"""US6744570B1/library-b: miniature camera lens with plastic aspheres, f/4. Optiland 0.7.1."""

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
    (3.085, 1.254, (1.48749, 70.44), -0.46097, 1.6932e-03, -1.1741e-04, 5.7949e-05, -7.1896e-05),
    (132.361, 0.519, None, -15, 2.7344e-03, -2.6419e-03, -7.5325e-05, 7.308e-05),
    (INF, 1.333, None),  # stop
    (-2.84, 1.37, (1.53048, 55.72), 1, -3.1677e-02, -7.5942e-03, 9.1685e-03, 4.1558e-04),
    (-1.406, 0.215, None, -0.75448, -5.2179e-03, 2.5889e-03, -6.8847e-05, 4.7898e-04),
    (-2.977, 1.421, (1.5834, 30.23), -0.9599, -1.8898e-02, 5.4964e-03, 3.2997e-04, -2.6481e-04),
    (-4.231, 0.2, None),
    (-3.893, 0.929, (1.53048, 55.72), 0, 4.8378e-04, 6.0634e-04, 1.9793e-05, -1.6558e-06),
    (4.977, 0.5, None, -7, -1.6306e-02, 9.814e-04, -4.1108e-05, 6.5479e-07),
    (INF, 0.7, (1.5168, 64.2)),
    (INF, 0.5396698903, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=11, stop=3, angles=FIELDS):
    lens = Optic("US6744570B1/library-b")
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
    """Largest distance from the image center, over a polar grid on the whole pupil."""
    radius, turn = np.meshgrid(np.linspace(0, 1, 101), np.linspace(0, 2 * np.pi, 361))
    px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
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
    "f_f1": f / f1,
    "f_fr": f / f_rear,
    "t4_f": ROWS[7][1] / f,
    "f1_f3": abs(f1 / f3),
    "dist": 100 * (4.4 / (scale * math.tan(math.radians(angle))) - 1),
    "zemax_f": abs(f),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
