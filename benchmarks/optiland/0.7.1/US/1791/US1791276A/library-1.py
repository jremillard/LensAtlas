"""US1791276A/library-1: five-element microscope objective, f/3.33. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 5, 10)

ROWS = [  # radius, thickness, (index, Abbe number)
    (101, 16, (1.62, 36.3)),
    (-258, 1, None),
    (INF, 6, (1.6073, 59.5)),
    (33.19, 99.5, None),
    (120.1, 14, (1.6073, 59.5)),
    (-113, 0, None),
    (387, 7, (1.7174, 29.5)),
    (59.28, 4, None),
    (87.1, 14, (1.5163, 64)),
    (-118.1, 164.3607986, None),  # stop
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US1791276A/library-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 10,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 30)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])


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


y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
print(json.dumps({"f": f, "zemax_f": abs(f), "zemax_bf": -value(y[-2]) / value(u[-2]), "zemax_ih": largest()}))
