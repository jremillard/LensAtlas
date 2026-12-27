"""US9753250B2/example-12: thirteen-element fast wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 33.145
EPD = 36 / 1.43

ROWS = [  # radius, thickness, glass, K, A4 to A8
    (80.03, 2, (1.48749, 70.23)),
    (24.79, 10.08, None),
    (11434.72, 1.5, (1.497, 81.54), 0, -7.05141e-06, 4.10562e-09, 0),
    (69.506, 4, None, 0, -1.51948e-06, 1.38816e-09, 1.13645e-11),
    (1083.435, 5.28, (1.85135, 40.1)),
    (-45.28, 1.5, (1.51823, 58.9)),
    (-611.836, 12.99, None),
    (-30.701, 1.5, (1.6398, 34.46)),
    (-71.987, 0.2, None),
    (-606.938, 6.6, (1.72916, 54.68)),
    (-45.343, 0.2, None),
    (188.812, 7.15, (1.72916, 54.68)),
    (-59.131, 0.2, None),
    (71.464, 9.43, (1.497, 81.61)),
    (-42.688, 1.5, (1.85478, 24.8)),
    (-161.815, 1, None),
    (INF, 4, None),
    (134.409, 1.5, (1.58313, 59.38), 0, -5.54541e-06, 0, 0),
    (26.958, 13.18, None, 0, -4.04947e-06, -4.34102e-09, -1.06011e-11),
    (65.232, 6.71, (1.72916, 54.68)),
    (-53.288, 1.27, None),
    (31.796, 2, (1.85478, 24.8)),
    (26.344, 13.14, None),
    (-33.487, 1.5, (1.85478, 24.8)),
    (-43.024, 13.06, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-12")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {"surface_type": "even_asphere", "conic": conic,
                 "coefficients": [0.0, *terms]}  # starts with r^2
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 17,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2()), "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y))}
print(json.dumps(out))
