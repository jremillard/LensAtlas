"""US2117252A/library-a: six-element double Gauss camera lens, f/6. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 18, 25)

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.4, 8, (1.61, 53.3)),
    (265, 0.5, None),
    (40.4, 14.6, (1.6234, 56.2)),
    (226.7, 4, (1.6083, 39.6)),
    (24.7, 10, None),
    (INF, 10, None),  # stop
    (-28.9, 4, (1.6054, 38)),
    (46.4, 13, (1.6209, 57.2)),
    (-37.4, 0.5, None),
    (178.9, 8.1, (1.6234, 56.2)),
    (-104, 65.77345145, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US2117252A/library-a")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 6,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 6)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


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
