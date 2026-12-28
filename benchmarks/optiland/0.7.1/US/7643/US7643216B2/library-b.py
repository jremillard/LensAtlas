"""US7643216B2/library-b: stereo microscope objective, 6 elements, f/1.8. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 6, 12)

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 10, None),
    (-613.122, 14, (1.62247, 63.19)),
    (-41.8692, 7.8, (1.51872, 63.96)),
    (-152.2544, 11.20295, None),
    (-45.6448, 8.7, (1.61664, 44.27)),  # stop
    (-120.5853, 1.91858, None),
    (128.6295, 14.7, (1.49845, 81.05)),
    (-101.082, 0.15, None),
    (133.3541, 9.7, (1.75844, 52.09)),
    (45.975, 27, (1.49845, 81.05)),
    (-109.0283, 81.10256702, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7643216B2/library-b")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 5,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 1.8)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    # no ray reaches the bottom edge of the stop at 12 degrees: that ray is NaN and left out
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
