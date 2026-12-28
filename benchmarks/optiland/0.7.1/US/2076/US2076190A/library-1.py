"""US2076190A/library-1: Petzval projection lens with field flattener, f/1.6. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618  # for the values of the patent
ZEMAX = 0.55  # for the values of the Zemax file
FIELDS = (0, 5, 8)

FRONT = (1.52628, 59.6)
MIDDLE = (1.51385, 64)
FLINT = (1.61644, 36.6)
LISTED = {FRONT: 1.5281676, FLINT: 1.6200119, MIDDLE: 1.5155689}  # indices at 0.55 um

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.4, 21.9, FRONT),  # stop
    (-68.3, 3.52, FLINT),
    (936, 77.3, None),
    (34.75, 17.54, MIDDLE),
    (-53.4, 3.52, FLINT),
    (235.5, 19.6, None),
    (-34.75, 1.985, FLINT),
    (-246.8, 5.483242792, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=8, wave=D):
    lens = Optic("US2076190A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS[first - 1 : last], start=1):
        if glass is None:
            material = "air"
        elif wave == ZEMAX:
            material = IdealMaterial(LISTED[glass])
        else:
            material = AbbeMaterial(*glass, model="buchdahl")
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 1
        )
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("imageFNO", 1.6)
    lens.fields.set_type("angle")
    for angle in FIELDS:
        lens.fields.add(y=angle)
    lens.wavelengths.add(wave, is_primary=True)
    return lens


def back_focus(lens):
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def largest(lens):
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for angle in FIELDS:
        rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, ZEMAX)
        out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


patent = build()
zemax = build(wave=ZEMAX)
zemax.ray_tracer.set_aiming("robust")
out = {
    "f": value(patent.paraxial.f2()),
    "f_1_3": value(build(1, 3).paraxial.f2()),
    "f_4_6": value(build(4, 6).paraxial.f2()),
    "f_7_8": value(build(7, 8).paraxial.f2()),
    "bf": back_focus(patent),
    "zemax_f": abs(value(zemax.paraxial.f2())),
    "zemax_bf": back_focus(zemax),
    "zemax_ih": largest(zemax),
}
print(json.dumps(out))
