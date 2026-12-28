"""US7821720B2/library-a: very wide endoscope objective, f/1.92. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618  # for the values of the patent
ZEMAX = 0.55  # for the values of the Zemax file, which has other indices
FIELDS = (0, 25, 50, 85)
STOP = 5

ROWS = [  # radius, thickness, (index, Abbe number), index of the Zemax file at 0.55 um
    (24, 0.25, None, None),
    (23.24, 0.42, (1.562712, 63.76), 1.5636941),
    (0.80385, 0.703, None, None),
    (INF, 1.44, (1.755201, 27.58), 1.7629203),
    (INF, 0.1, None, None),  # stop
    (-4.83861, 0.807, (1.62041, 60.32), 1.6232119),
    (-1.81488, 0.1, None, None),
    (4.91982, 1.098, (1.559702, 63.97), 1.5607084),
    (-3.63847, 0.098, None, None),
    (2.6188, 1.2, (1.62041, 60.32), 1.6232119),
    (-1.94907, 0.433, (1.755201, 27.58), 1.7629203),
    (INF, 0.1, None, None),
    (INF, 1.5, (1.4585, 67.8), 1.4599516),
    (INF, 0.087, None, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=14, stop=STOP, wave=D):
    lens = Optic("US7821720B2/library-a")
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
    lens.set_aperture("EPD", 0.5)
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
    "f_2_5": value(build(2, 5, stop=5).paraxial.f2()),
    "f_6_14": value(build(6, 14, stop=6).paraxial.f2()),
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
