"""US7830620B2/example-10: six-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, (index, Abbe number) or None
    (-27.54, 0.7, (1.7725, 49.6)),
    (5.94, 1.84, None),
    (13.84, 2.5, (1.788, 47.4)),
    (-19.55, 0.1, None),
    (9.44, 3.0, (1.8348, 42.7)),
    (-16.44, 1.27, None),
    (INF, 0.77, None),
    (-7.45, 1.07, (1.9229, 18.9)),
    (8.72, 0.57, None),
    (INF, 2.5, (1.883, 40.8)),
    (-7.0, 0.1, None),
    (9.3, 2.2, (1.5831, 59.4)),
    (-57.01, 3.95, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, stop):
    lens = Optic("US7830620B2/example-10")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(table) + 1)
    # F-number not needed for the chief ray; the pupil size only sets the paraxial ray.
    lens.set_aperture("EPD", 1.0)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=23.4)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, 7)
out = {"f": value(lens.paraxial.f2())}
for number, first in enumerate((1, 3, 5, 8, 10, 12), start=1):  # front surface
    element = build(ROWS[first - 1 : first + 1], 1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
# Cut after surface 13: the back focus with the plate as air.
y, u = build(ROWS[:13], 7).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
