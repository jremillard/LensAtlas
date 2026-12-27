"""LensLibrary/Liang2002b: endoscope objective for confocal microendoscopy. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVE = 0.64
HEIGHTS = (0.0, 0.0625, 0.125)

BK7 = Material("N-BK7", "schott")
PMMA = IdealMaterial(n=1.4897314)  # listed in lens.md

ROWS = [  # radius, thickness, material, conic
    (INF, 0.15, "air", 0.0),
    (INF, 1.0, PMMA, 0.0),
    (-1.019295, 0.15, "air", 0.5844),
    (1.152679, 2.0, PMMA, -1.933),
    (INF, 0.5, "air", 0.0),  # stop
    (1.632929, 2.0, PMMA, -3.984),
    (INF, 3.610551, "air", 0.0),
]

lens = Optic("LensLibrary/Liang2002b")
lens.surfaces.add(index=0, thickness=0.17, material=BK7)
for i, (radius, thickness, material, conic) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        conic=conic, is_stop=i == 5,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("objectNA", 0.4)
lens.fields.set_type("object_height")
for height in HEIGHTS:
    lens.fields.add(y=height)
lens.wavelengths.add(WAVE, is_primary=True)


def value(x):
    return float(np.ravel(x)[0])


# collimated ray for the focal length and the back focus
y, u = lens.paraxial.trace_generic(1.0, 0.0, -1.0, WAVE)
marginal_y, marginal_u = lens.paraxial.marginal_ray()
n_object = value(BK7.n(WAVE))
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for height in HEIGHTS:
    rays = lens.trace_generic(0, height / HEIGHTS[-1], px, py, WAVE)
    ok = np.ravel(rays.i) > 0
    largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": abs(1.0 / value(u[-1])),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_mag": abs(n_object * value(marginal_u[0]) / value(marginal_u[-2])),
    "zemax_ih": float(largest),
}))
