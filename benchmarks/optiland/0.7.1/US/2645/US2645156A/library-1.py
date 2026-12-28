"""US2645156A/library-1: Heliar-type five-element camera lens, f/3.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 17.7, 26.6)

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.81, 7.702, (1.6511, 58.6)),
    (-89.35, 1.849, (1.60266, 38.4)),
    (580.308, 3.521, None),
    (-80.63, 1.849, (1.64282, 47.9)),
    (28.34, 4.625, None),
    (INF, 2.554, None),  # stop
    (INF, 1.849, (1.58241, 40.6)),
    (32.19, 7.271, (1.69347, 53.5)),
    (-52.99, 82.04567992, None),
]


MEMBERS = {"f12": (1, 3), "f3": (4, 5), "f45": (7, 9)}  # first and last surface


def value(x):
    return float(np.ravel(x)[0])


def member_focal_length(first, last):
    """Focal length of one member alone in air at the d line."""
    part = Optic()
    part.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS[first - 1 : last], start=1):
        part.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == 1,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )  # fmt: skip
    part.surfaces.add(index=last - first + 2)
    part.set_aperture("EPD", 1.0)
    part.fields.set_type("angle")
    part.fields.add(y=0)
    part.wavelengths.add(WAVES[1], is_primary=True)
    return value(part.paraxial.f2())


lens = Optic("US2645156A/library-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 6,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 3.5)
lens.fields.set_type("angle")
for angle in FIELDS:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
lens.ray_tracer.set_aiming("robust")


VIGNETTING = {
    0: (0.0, 0.0),
    17.7: (0.0569482, 0.0569544),
    26.6: (0.150454, 0.228827),
}  # field: (VDY, VCY)


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    for angle in FIELDS:
        shift, cut = VIGNETTING[angle]
        px, py = np.zeros(2), np.array([shift + 1 - cut, shift - 1 + cut])
        for wave in WAVES:
            rays = lens.trace_generic(0, angle / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
bf = -value(y[-2]) / value(u[-2])
out = {"f": f, "bf": bf}
out |= {name: member_focal_length(*surfaces) for name, surfaces in MEMBERS.items()}
out |= {"zemax_f": abs(f), "zemax_bf": bf, "zemax_ih": largest()}
print(json.dumps(out))
