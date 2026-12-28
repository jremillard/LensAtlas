"""US7643216B2/library-d: stereo microscope objective, 7 elements, f/1.23. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 6, 10)

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 10, None),
    (125.885, 12.2, (1.498, 81.1)),
    (-68.294, 4.5, (1.716, 53.6)),
    (-237.162, 8.2, None),
    (-48.347, 14.4, (1.489, 70.2)),  # stop
    (-89.771, 1.77, None),
    (254.821, 17.9, (1.44, 94.6)),
    (-71.814, 0.2, None),
    (415.764, 4.5, (1.716, 53.6)),
    (46.308, 20.5, (1.44, 94.6)),
    (-135.296, 0.21, None),
    (46.98, 15, (1.498, 81.1)),
    (378.759, 49.65037347, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643216B2/library-d")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 5,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 1.23)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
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
