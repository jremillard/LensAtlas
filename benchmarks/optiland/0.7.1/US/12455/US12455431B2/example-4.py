"""US12455431B2/example-4: nine-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 51.417
EPD = 6.3 / 2.88

ROWS = [  # radius, thickness, glass, K, A4 to A14
    (10.242, 0.4, (1.883, 40.8)),
    (3.541, 3.65, None),
    (-13.689, 0.35, (1.497, 81.6)),
    (6.727, 1.82, (1.95375, 32.3)),
    (-21.979, 0.8, None),
    (INF, 0.82, None),
    (6.613, 2.38, (1.59201, 67), 0, -7.20609e-04, 2.51245e-04, -1.65099e-04, 3.41574e-05, -3.88816e-06, 0),
    (-5.869, 0.1, None, 0, -1.05929e-02, 1.69234e-03, -1.53149e-04, 0, 0, 0),
    (-5.405, 0.35, (1.80809, 22.8)),
    (19.222, 0.4, None),
    (10.211, 1.08, (1.85135, 40.1), 0, -8.68169e-03, 6.06804e-04, 3.27045e-05, -3.01469e-06, 0, 0),
    (-15.94, 2.09, None, 0, -1.27865e-03, -2.01475e-04, 7.66873e-05, -2.42045e-06, 0, 0),
    (-16.67, 0.4, (1.6398, 34.5)),
    (15.775, 1.1, (1.497, 81.6)),
    (34.716, 1.98, None),
    (38.126, 1.91, (1.6707, 19.3), 0, 1.48847e-03, -2.07594e-04, 1.309e-05, -4.07412e-07, 6.30006e-09, -3.93673e-11),
    (-22.882, 0.5, None, 0, 2.87532e-03, -2.51549e-04, 1.12199e-05, -2.36244e-07, 1.86665e-09, 0),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.71, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 1.2, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US12455431B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {"surface_type": "even_asphere", "conic": conic,
                     "coefficients": [0.0, *terms]}  # starts with r^2
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == 6,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
lens.ray_tracer.set_aiming("robust")
# Cut after surface 17, the last one with power: the paraxial focus is the back focus in air.
y, u = build(ROWS[:17]).paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
