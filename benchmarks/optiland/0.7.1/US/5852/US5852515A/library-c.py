"""US5852515A/library-c: stereo microscope objective, six elements, f = 200. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 2, 4)

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.1653, 7, (1.48749, 70.21)),
    (200.473, 0.8, None),
    (45.1729, 4.9, (1.497, 81.61)),
    (74.1478, 1, None),
    (31.2811, 11.4965, (1.497, 81.61)),
    (139.0851, 5.6941, (1.8044, 39.59)),
    (21.0069, 28.9681, None),  # stop
    (-27.1947, 4.2, (1.48749, 70.21)),
    (-79.5088, 1.9322, None),
    (84.549, 5.0287, (1.6398, 34.46)),
    (INF, 71.57962344, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=11, stop=7, epd=50):
    lens = Optic("US5852515A/library-c")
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
bf = -value(y[-2]) / value(u[-2])
out = {"f": f, "wd": bf, "zemax_f": abs(f), "zemax_bf": bf, "zemax_ih": largest()}
for first, last in ((1, 4), (5, 7), (8, 9), (10, 11)):
    out[f"f_{first}_{last}"] = value(build(first, last, stop=first).paraxial.f2())
print(json.dumps(out))
