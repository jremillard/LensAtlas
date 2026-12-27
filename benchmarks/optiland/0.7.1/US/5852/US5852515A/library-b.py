"""US5852515A/library-b: stereo microscope objective, f/6. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 2, 4)

ROWS = [  # radius, thickness, (index, Abbe number)
    (59.9883, 7, (1.48749, 70.21)),
    (-305.8585, 1, None),
    (45.2752, 7.652, (1.497, 81.61)),
    (77.3291, 6.3079, None),  # stop
    (48.3261, 8.3698, (1.51633, 64.15)),
    (-184.8373, 5.1552, (1.6668, 33.05)),
    (28.9792, 6.5, None),
    (-74.8316, 3.5, (1.58913, 61.18)),
    (46.0791, 18.3043, None),
    (123.5716, 6, (1.74077, 27.79)),
    (-300.052, 150.2015475, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=11, stop=4, epd=50):
    lens = Optic("US5852515A/library-b")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass = ROWS[number - 1]
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )  # fmt: skip
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in FIELDS:
        lens.fields.add(y=angle)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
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
bf = -value(y[-2]) / value(u[-2])
out = {"f": f, "wd": bf, "zemax_f": abs(f), "zemax_bf": bf, "zemax_ih": largest()}
for first, last in ((1, 4), (5, 7), (8, 9), (10, 11)):
    out[f"f_{first}_{last}"] = value(build(first, last, stop=first).paraxial.f2())
print(json.dumps(out))
