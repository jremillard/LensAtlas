"""US5852515A/library-a: stereo microscope objective, four elements, f = 300. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 2, 4)

ROWS = [  # radius, thickness, (index, Abbe number)
    (128.4194, 5, (1.497, 81.61)),
    (-1400.5103, 2, None),
    (58.7447, 6.5842, (1.6779, 55.33)),
    (-380.3135, 3.1819, (1.64769, 33.8)),  # stop
    (167.1297, 2.073, None),
    (263.7734, 11.213, (1.6779, 55.33)),
    (47.1098, 229.9412597, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=7, stop=4, epd=50):
    lens = Optic("US5852515A/library-a")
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
for first, last in ((1, 2), (3, 5), (6, 7)):
    out[f"f_{first}_{last}"] = value(build(first, last, stop=first).paraxial.f2())
print(json.dumps(out))
