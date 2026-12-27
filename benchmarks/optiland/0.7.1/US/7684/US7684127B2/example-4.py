"""US7684127B2/example-4: 5-element 157.6 degree wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (22.39, 1.3, (1.7725, 49.6)),
    (4.45, 1.69, None),
    (7.5, 0.8, (1.8348, 42.7)),
    (2.85, 5.32, None),
    (8.54, 2.47, (1.7999, 29.8)),
    (-11.84, 1, None),
    (INF, 1.47, None),  # stop
    (5.76, 2.05, (1.713, 53.9)),
    (-2.6, 0.8, (1.9229, 18.9)),
    (-9.45, 3.21, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US7684127B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 7,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", 1.92 / 2)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=78.8)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
# Cut after surface 10, the paraxial focus is the back focus without the plate, in air.
y, u = build(ROWS[:10]).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
