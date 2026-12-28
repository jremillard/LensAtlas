"""US10587786B2/example-3: cemented two-element camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, (index, Abbe number) or None
    (INF, 0.0, None),
    (3.3194, 1.7, (1.65844, 50.84)),
    (-2.1131, 0.5, (1.7552, 27.57)),
    (-14.8694, 3.65, None),
    (INF, 0.10277, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table):
    lens = Optic("US10587786B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 1,
        )
    lens.surfaces.add(index=len(table) + 1, radius=-10.0)  # curved image
    lens.set_aperture("EPD", 5.0 / 10.0)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


# Cut after surface 4, the last surface with power.
y, u = build(ROWS[:4]).paraxial.marginal_ray()
print(json.dumps({"f": value(build(ROWS).paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}))
