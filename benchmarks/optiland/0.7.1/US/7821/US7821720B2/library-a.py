"""US7821720B2/library-a: very wide endoscope objective, f/1.92. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.55
FIELDS = (0, 25, 50, 85)

ROWS = [  # radius, thickness, (index, Abbe number)
    (24, 0.25, None),
    (23.24, 0.42, (1.562, 71.2)),
    (0.80385, 0.703, None),
    (INF, 1.44, (1.755, 20.1)),
    (INF, 0.1, None),  # stop
    (-4.83861, 0.807, (1.62, 41)),
    (-1.81488, 0.1, None),
    (4.91982, 1.098, (1.559, 70.2)),
    (-3.63847, 0.098, None),
    (2.6188, 1.2, (1.62, 41)),
    (-1.94907, 0.433, (1.755, 20.1)),
    (INF, 0.1, None),
    (INF, 1.5, (1.458, 50)),
    (INF, 0.087, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=14, stop=5):
    lens = Optic("US7821720B2/library-a")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass = ROWS[number - 1]
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", 0.5)
    lens.fields.set_type("angle")
    for angle in FIELDS:
        lens.fields.add(y=angle)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


def largest():
    """Largest distance from the image center, over a polar grid on the whole pupil."""
    radius, turn = np.meshgrid(np.linspace(0, 1, 101), np.linspace(0, 2 * np.pi, 361))
    px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
    out = 0.0
    for angle in FIELDS:
        rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, WAVE)
        out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build()
lens.ray_tracer.set_aiming("robust")
y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
out = {"f": f, "zemax_f": abs(f), "zemax_bf": -value(y[-2]) / value(u[-2]), "zemax_ih": largest()}
out["f_2_5"] = value(build(2, 5).paraxial.f2())
out["f_6_14"] = value(build(6, 14, stop=6).paraxial.f2())
print(json.dumps(out))
