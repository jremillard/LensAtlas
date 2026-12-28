"""US7821720B2/library-c: very wide endoscope objective, f/2.84. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618  # for the values of the patent
ZEMAX = 0.55  # for the values of the Zemax file, which has other indices
FIELDS = (0, 25, 50, 75)  # the fields of the Zemax file
STOP = 6

ROWS = [  # radius, thickness, (index, Abbe number), index of the Zemax file at 0.55 um
    (10, 0.25, None, None),
    (9.8, 0.323, (1.743798, 44.86), 1.7450042),
    (0.99, 0.226, None, None),
    (1.95491, 0.3, (1.755201, 27.58), 1.7629203),
    (18.8461, 0.33, None, None),
    (INF, 0.1, None, None),  # stop
    (-1.74834, 0.878, (1.743972, 44.85), 1.7446552),
    (-1.18107, 0.1, None, None),
    (2.60415, 1.283, (1.640639, 56.61), 1.6421442),
    (-1.33195, 0.4, (1.755201, 27.58), 1.7629203),
    (-3.56468, 0.2, None, None),
    (INF, 1.5, (1.4585, 67.8), 1.4599516),
    (INF, 0.11, None, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=13, stop=STOP, wave=D):
    lens = Optic("US7821720B2/library-c")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass, zemax = ROWS[number - 1]
        if glass is None:
            material = "air"
        elif wave == ZEMAX:
            material = IdealMaterial(zemax)
        else:
            material = AbbeMaterial(*glass, model="buchdahl")
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop, material=material
        )
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", 0.45)
    lens.fields.set_type("angle")
    for angle in FIELDS:
        lens.fields.add(y=angle)
    lens.wavelengths.add(wave, is_primary=True)
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    px, py = np.zeros(2), np.array([1.0, -1.0])
    for angle in FIELDS:
        rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, ZEMAX)
        out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build(wave=ZEMAX)
lens.ray_tracer.set_aiming("robust")
y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(build().paraxial.f2()),
    "f_2_5": value(build(2, 5, stop=2).paraxial.f2()),
    "f_7_13": value(build(7, 13, stop=7).paraxial.f2()),
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
