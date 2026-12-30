"""US2076190A/library-1: Petzval projection lens with field flattener, f/1.6. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
FIELDS = (0, 5, 8)

FRONT = (1.52628, 59.6)
MIDDLE = (1.51685, 64)
FLINT = (1.61644, 36.6)

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.4, 21.9, FRONT),  # stop
    (-68.3, 3.52, FLINT),
    (936, 77.3, None),
    (34.75, 17.54, MIDDLE),
    (-53.4, 3.52, FLINT),
    (235.5, 19.6, None),
    (-34.75, 1.985, FLINT),
    (-246.8, 5.33789, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=8):
    lens = Optic("US2076190A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS[first - 1 : last], start=1):
        material = AbbeMaterial(*glass, model="buchdahl") if glass else "air"
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 1
        )
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("imageFNO", 1.6)
    lens.fields.set_type("angle")
    for angle in FIELDS:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


def back_focus(lens):
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {
    "f": value(lens.paraxial.f2()),
    "f_1_3": value(build(1, 3).paraxial.f2()),
    "f_4_6": value(build(4, 6).paraxial.f2()),
    "f_7_8": value(build(7, 8).paraxial.f2()),
    "bf": back_focus(lens),
}
print(json.dumps(out))
