"""US10634875B2/example-4: six-element miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 3.81
F_NUMBER = 1.94
HALF_FIELD = 41.5

L1 = L4 = (1.5443, 55.86)
L2 = (1.6503, 21.54)
L3 = L5 = L6 = (1.5348, 55.66)
FILTER = (1.5168, 64.2)

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (INF, -0.3391, None),
    (1.4, 0.5847, L1, -0.7735858, 7.820558e-03, 1.013161e-01, -1.282611e-01, -8.881009e-02, 3.774228e-01, -3.856298e-01, 1.125468e-01),
    (5.8404, 0.0556, None, 0, -1.806918e-01, 4.280997e-01, -8.956432e-01, 1.1098e+00, -7.74074e-01, 2.157429e-01, -2.486641e-08),
    (57.1297, 0.22, L2, 0, -1.45835e-01, 6.622666e-01, -1.290469e+00, 1.655731e+00, -1.131347e+00, 3.293624e-01, 7.69774e-03),
    (4.734, 0.3016, None, 22.86363, -2.772016e-02, 3.087291e-01, 1.466159e-01, -2.441146e+00, 5.982576e+00, -6.25538e+00, 2.557918e+00),
    (7.3135, 0.3064, L3, 51.21546, -1.554182e-01, -1.379971e-01, 8.967375e-01, -3.630127e+00, 7.114816e+00, -7.1596e+00, 2.953821e+00),
    (13.035, 0.464, None, 0, -1.597621e-01, 3.463652e-01, -1.279605e+00, 2.173426e+00, -2.023319e+00, 8.554315e-01, -7.526724e-02),
    (-2.8935, 0.4602, L4, 0, -8.52889e-02, 4.318799e-01, -1.022763e+00, 1.359675e+00, -1.088157e+00, 4.568466e-01, -7.496076e-02),
    (-0.9009, 0.0398, None, -4.031063, -5.194201e-02, 5.989102e-02, -1.097012e-01, 1.501986e-01, -8.980227e-02, 2.40795e-02, -2.418133e-03),
    (-38.7214, 0.4601, L5, 0, -3.089781e-03, -1.511573e-01, 1.321732e-01, -5.079135e-02, 1.038107e-02, -1.101947e-03, 4.782552e-05),
    (1.1651, 0.2983, None, -9.102865, -7.087347e-02, 2.067839e-02, -5.760803e-03, 1.132306e-03, -1.551464e-04, 1.02513e-05, 0),
    (INF, 0.21, FILTER),
    (INF, 0.7393, None),
    (-6.3012, 0.34, L6, 0, 2.364875e-02, -2.96867e-03, 1.318979e-04, 6.8351e-06, -7.856288e-07, 1.824627e-08, 0),
    (INF, 0.02, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10634875B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 1,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", FOCAL / F_NUMBER)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
