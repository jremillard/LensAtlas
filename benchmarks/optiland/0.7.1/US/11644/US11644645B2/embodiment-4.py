"""US11644645B2/embodiment-4: four-element wide-angle phone lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

P = (1.5444, 55.82)
ROWS = [  # radius, thickness, glass, K, A4 to A20
    (INF, -0.923, None),
    (-15.285, 0.454, P, -99, 3.6795e-01, -2.2904e-01, -2.6071e-01, 1.6155e+00, -3.4295e+00, 4.2642e+00, -3.1714e+00, 1.3026e+00, -2.2639e-01),
    (3.06, 0.516, None, 14.598, 7.7136e-01, -2.3005e+00, 2.6594e+01, -2.3152e+02, 1.2413e+03, -4.0201e+03, 7.7157e+03, -8.0363e+03, 3.4665e+03),
    (14.414, 0.681, P, -99, -2.1387e-01, -5.1409e+00, 1.774e+02, -3.8356e+03, 4.9176e+04, -3.8601e+05, 1.809e+06, -4.6531e+06, 5.0817e+06),
    (15.938, 0.068, None, 90.249, -1.3076e+00, 1.452e+00, 1.769e+01, -2.4699e+02, 1.4138e+03, -4.642e+03, 9.0039e+03, -9.5889e+03, 4.3146e+03),
    (1.231, 0.923, P, -7.5744, -5.0815e-01, 3.4283e+00, -1.8444e+01, 6.1569e+01, -1.3516e+02, 1.7721e+02, -1.1449e+02, 8.4702e+00, 1.9585e+01),
    (-0.487, 0.03, None, -2.4032, 2.503e+00, -1.7806e+01, 8.1379e+01, -2.414e+02, 4.647e+02, -5.797e+02, 4.5274e+02, -2.0121e+02, 3.8834e+01),
    (4.078, 0.283, (1.67, 19.39), 8.9129, 5.7145e-01, -6.5203e+00, 2.5767e+01, -6.3384e+01, 9.5862e+01, -8.9502e+01, 5.0789e+01, -1.6214e+01, 2.2567e+00),
    (0.51, 0.3, None, -5.7097, -1.8057e-01, 4.3057e-02, -5.031e-02, 1.1516e-02, 8.434e-02, -9.7236e-02, 4.6025e-02, -1.0268e-02, 8.8857e-04),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.563, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644645B2/embodiment-4")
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
lens.set_aperture("EPD", 1.43 / 2.2)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=57.4)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
