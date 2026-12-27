"""US11966025B2/table-5: nine-element miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 3.877
F_NUMBER = 1.9
HALF_FIELD = 36.05

P = (1.544, 55.9)
Q = (1.639, 23.5)
L9 = (1.535, 55.7)
FILTER = (1.517, 64.2)

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (INF, -0.297, None),
    (1.831, 0.202, P, -0.15808, -1.1222e-02, -1.9743e-02, 5.6408e-02, -6.3535e-02, 4.3193e-02, -1.3272e-02, 1.1569e-03),
    (1.4, 0.03, None, -0.60168, -4.4107e-02, -1.2365e-02, -2.4075e-03, 5.2116e-03, 1.0662e-02, 7.5511e-03, -7.4303e-03),
    (1.472, 0.515, P, -0.27275, -2.3651e-02, -1.5823e-02, -2.4582e-03, 3.3604e-03, 3.8679e-03, 2.1599e-03, 8.9408e-04),
    (19.898, 0.055, None, 334.48, -1.1749e-01, 3.5763e-01, -5.032e-01, 3.7157e-01, -1.5573e-01, 2.6252e-02, 7.7708e-03),
    (3.344, 0.264, Q, -41.773, -1.6324e-01, 3.8341e-01, -5.2645e-01, 3.7252e-01, -1.4518e-01, 3.2962e-02, -1.1045e-03),
    (1.773, 0.144, None, -15.131, 9.8608e-02, -2.3827e-01, 4.6794e-01, -5.4874e-01, 3.2861e-01, -5.7347e-02, -8.3229e-03),
    (4.661, 0.484, P, -7.5698, -9.7336e-03, -2.3412e-02, 3.389e-02, -2.7703e-02, 3.0701e-02, -5.1594e-03, 3.0602e-04),
    (-25.659, 0.15, None, 468.75, -6.1782e-03, -3.8336e-02, 5.5416e-03, 2.7125e-03, 4.6707e-03, -2.0306e-04, -2.8753e-03),
    (-10.753, 0.273, P, 89.031, -4.0085e-02, 1.8497e-02, -1.5709e-02, -6.1288e-03, -2.9461e-03, -1.5183e-03, 1.8159e-04),
    (-11.57, 0.174, None, 82.936, -4.6678e-02, -4.5625e-03, 1.0825e-02, -1.2162e-02, -5.243e-03, -3.516e-04, 2.0405e-03),
    (-38.571, 0.322, P, -18398, -3.4245e-02, -5.6962e-02, -3.0238e-02, 3.393e-03, 1.8507e-03, 2.2296e-03, 1.7756e-03),
    (-11.282, 0.083, None, 70.458, -1.158e-01, 1.0323e-01, -1.2717e-01, -1.2329e-01, 3.1046e-01, -2.0413e-01, 4.6259e-02),
    (-2.647, 0.22, Q, 1.1627, -2.7844e-02, 2.3511e-01, -4.2621e-01, 3.9831e-01, -1.7397e-01, 2.4614e-02, 9.9334e-04),
    (-3.42, 0.043, None, -31.975, -1.4553e-01, 2.5575e-01, -3.0537e-01, 2.1777e-01, -8.0348e-02, 1.1722e-02, -4.3726e-05),
    (2.403, 0.616, P, -15.183, -6.0073e-02, 4.9964e-02, -9.7015e-02, 5.2313e-02, -1.5807e-02, 2.8776e-03, -1.366e-04),
    (4.271, 0.436, None, -40.267, -1.7112e-02, 1.1966e-02, -2.5926e-02, 1.1171e-02, -1.7463e-03, 8.2123e-05, 1.1504e-06),
    (6.696, 0.419, L9, -5.3612, -3.4608e-01, 1.8601e-01, -5.847e-02, 1.3615e-02, -2.2577e-03, 2.3047e-04, -1.1241e-05),
    (1.647, 0.35, None, -2.8152, -2.4102e-01, 1.5843e-01, -7.4356e-02, 2.2805e-02, -4.1899e-03, 4.1311e-04, -1.6787e-05),
    (INF, 0.21, FILTER),
    (INF, 0.092, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11966025B2/table-5")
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
