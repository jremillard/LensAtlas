"""US1998704A/library-b: five-element Sonnar-type camera lens, f/2.8. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 6, 9)

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.5, 7, (1.6711, 47.3)),
    (94.88, 0.4, None),
    (24.92, 10.6, (1.54, 59.6)),
    (-162.9, 1.4, (1.6398, 34.6)),
    (19.1, 6, None),
    (INF, 7.2, None),  # stop
    (-242.84, 2, (1.4645, 65.7)),
    (37.12, 15.1, (1.6711, 47.3)),
    (-138.3, 57.67132216, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US1998704A/library-b")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 6,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 2.8)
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
print(
    json.dumps(
        {"f": f, "zemax_f": abs(f), "zemax_bf": -value(y[-2]) / value(u[-2]), "zemax_ih": largest()}
    )
)
