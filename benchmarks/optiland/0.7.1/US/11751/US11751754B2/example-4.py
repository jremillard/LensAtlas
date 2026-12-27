"""US11751754B2/example-4: 11-element endoscope objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.31, (1.883, 40.76)),
    (1.185, 1.4966, None),
    (-2.5987, 0.2782, (1.883, 40.76)),
    (1.8543, 0.8726, (1.80518, 25.42)),
    (-3.1589, 0.4373, None),
    (-4.4343, 0.5238, (1.51633, 64.14)),
    (-2.0077, 0.2805, (1.883, 40.76)),
    (-2.1264, 1.57194, None),
    (INF, 0, None),  # stop
    (2.2209, 0.4113, (1.48749, 70.23)),
    (-2.6888, 0.2805, (1.74077, 27.79)),
    (-16.1353, 0.2103, None),
    (-9.7228, 0.2805, (1.48749, 70.23)),
    (1.9879, 0.1414, None),
    (2.9777, 0.7659, (1.51742, 52.43)),
    (-1.6381, 0.2805, (1.95906, 17.47)),
    (-2.4236, 0.0542, None),
    (INF, 0.2828, (1.744, 44.78)),
    (-8.2626, 0.6812, None),
    (INF, 5.2147, (1.63854, 55.38)),
    (INF, -0.054355, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11751754B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 9,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 0.98 / 4.43)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=6.1)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
