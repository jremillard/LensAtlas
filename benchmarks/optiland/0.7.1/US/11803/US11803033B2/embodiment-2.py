"""US11803033B2/embodiment-2: five-element wide-angle phone lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

P = (1.5444, 55.82)
ROWS = [  # radius, thickness, glass, K, A4 to A20
    (INF, -0.951, None),
    (-9.425, 0.32, P, 6.3793, 3.2503e-01, -1.9541e-01, -6.0024e-02, 6.1925e-01, -1.1682e+00, 1.1917e+00, -7.0006e-01, 2.189e-01, -2.8136e-02),
    (5.61, 0.631, None, -7.9169, 4.3844e-01, 3.6827e-01, -3.2247e+00, 1.3579e+01, -3.4583e+01, 5.6165e+01, -5.4242e+01, 2.7519e+01, -5.6068e+00),
    (3.609, 0.556, P, -3.1915, 2.9669e-01, -6.736e+00, 9.2906e+01, -7.9615e+02, 4.3275e+03, -1.4942e+04, 3.1621e+04, -3.7284e+04, 1.8712e+04),
    (-2.874, 0.221, None, -8.0082, -9.8389e-02, -2.611e+00, 2.8558e+01, -1.7123e+02, 6.1159e+02, -1.3385e+03, 1.7554e+03, -1.2686e+03, 3.8977e+02),
    (3.437, 0.23, (1.661, 20.53), -56.001, -3.395e-01, 4.2611e-01, -9.2226e-01, -1.4054e+00, 1.1661e+01, -2.7195e+01, 3.3271e+01, -2.197e+01, 6.1791e+00),
    (2.497, 0.115, None, -16.586, -2.085e-01, 2.025e-01, 1.0407e-01, -1.3106e+00, 3.4432e+00, -4.8041e+00, 3.7803e+00, -1.5675e+00, 2.6404e-01),
    (-7.864, 1.219, P, 10.577, 8.1878e-02, -2.068e-01, 6.1567e-01, -6.4539e-01, -2.3441e-02, 6.0615e-01, -5.4504e-01, 2.1122e-01, -3.2105e-02),
    (-0.843, 0.089, None, -2.404, -1.2163e-01, 2.9145e-01, -8.9606e-01, 1.7716e+00, -2.189e+00, 1.6843e+00, -7.6724e-01, 1.8718e-01, -1.873e-02),
    (1.825, 0.498, (1.67, 19.39), -17.602, -1.4902e-01, 8.0359e-02, -1.5378e-01, 2.6611e-01, -3.0288e-01, 2.0097e-01, -7.5572e-02, 1.5016e-02, -1.2253e-03),
    (0.719, 0.5, None, -4.1608, -1.9058e-01, 1.819e-01, -1.3595e-01, 6.9156e-02, -2.3654e-02, 5.333e-03, -7.5636e-04, 6.0699e-05, -2.0815e-06),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.521, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11803033B2/embodiment-2")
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
lens.set_aperture("EPD", 2.102 / 2.25)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=60.0)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
