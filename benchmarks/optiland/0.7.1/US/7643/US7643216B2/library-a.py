"""US7643216B2/library-a: stereo microscope objective, f/0.9. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 5, 8)

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 10, None),
    (258.513, 8.8, (1.49845, 81.3)),
    (-79.7217, 6, (1.60718, 37.76)),
    (-193.866, 7.59559, None),
    (-48.6973, 9.4, (1.58482, 40.56)),  # stop
    (-172.7772, 6.71704, None),
    (-334.943, 22.7, (1.49845, 81.3)),
    (-65.5505, 0.2, None),
    (86.5932, 21.2, (1.49845, 81.3)),
    (-86.5932, 9, (1.74794, 44.6)),
    (-487.025, 0.2, None),
    (61.77, 10, (1.49845, 81.3)),
    (156.2255, 0.2, None),
    (45.6448, 12.7, (1.49845, 81.3)),
    (143.2834, 34.01168179, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643216B2/library-a")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 5,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 0.9)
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
bf = -value(y[-2]) / value(u[-2])
print(json.dumps({"f": f, "wd": bf, "zemax_f": abs(f), "zemax_bf": bf, "zemax_ih": largest()}))
