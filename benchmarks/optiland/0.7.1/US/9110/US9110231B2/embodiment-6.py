"""US9110231B2/embodiment-6: eleven-element inner focus lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 43.1737
EPD = 1 / 1.46

ROWS = [  # radius, thickness, glass, K, A4 to A12
    (1.2486, 0.0601, (1.58913, 61.3)),
    (0.7487, 0.7286, None),
    (-2.7607, 0.0515, (1.64769, 33.8)),
    (2.5187, 0.2194, (2.001, 29.1)),
    (-2.1962, 0.0217, None),
    (-1.7847, 0.0515, (1.58144, 40.9)),
    (3.7051, 0.0594, None),
    (1.1232, 0.257, (1.91082, 35.2)),
    (-1.8513, 0.0344, (1.78472, 25.7)),
    (0.7227, 0.2085, (1.816, 46.7)),
    (-13.9699, 0.0644, None),
    (INF, 0.2987, None),
    (-2.5038, 0.0387, (2.00178, 19.3), 0, -8.73195e-01, -7.86743e-01, -6.38964e+00, -9.61505e+00, 1.00121e+01),
    (-9.0871, 0.0319, None),
    (-42.2874, 0.4347, (1.91082, 35.2)),
    (-0.7908, 0.0445, None),
    (-1.1751, 0.4174, (1.54814, 45.8)),
    (-0.9089, 0.1132, None),
    (-0.6965, 0.043, (2.00178, 19.3), -0.464708, -8.89109e-01, 5.61149e+00, -1.1794e+01, 6.81379e+00, -2.12358e-01),
    (-4.2365, 0.172937, None, 25.7249, -9.92009e-01, 3.12457e+00, -4.90657e+00, 1.32791e+00, 1.74827e+00),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {"surface_type": "even_asphere", "conic": conic,
                 "coefficients": [0.0, *terms]}  # starts with r^2
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 12,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
