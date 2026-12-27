"""US10209485B2/example-2: four-element miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 42.0
EPD = 2.49 / 2.1

L1 = (1.5443, 55.86)
L2 = (1.6503, 21.54)
L3 = L4 = (1.5348, 55.66)

ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, -0.113, None),
    (1.198, 0.489, L1, 0, 1.539e-02, -4.73e-01, 1.627e+00, -3.099e+00, 0, 0, 0),
    (5.731, 0.279, None, 0, -2.5e-01, 9.864e-03, -2.204e+00, 2.885e+00, -1.261e+00, 0, 0),
    (-2.91, 0.22, L2, 0, -6.829e-01, -4.013e-01, -3.979e+00, 2.096e+01, -2.001e+01, 0, 0),
    (-7.565, 0.14, None, -9.778, 5.805e-02, -2.37e+00, 7.204e+00, -1.272e+01, 1.911e+01, -1.214e+01, 0),
    (-1.977, 0.569, L3, 0, 9.336e-01, -2.34e+00, 3.477e+00, -2.589e+00, 7.206e-01, 0, 0),
    (-0.693, 0.03, None, -4.649, -3.942e-01, 1.337e+00, -2.342e+00, 3.06e+00, -2.473e+00, 1.041e+00, -1.758e-01),
    (1.977, 0.44, L4, 0, -6.217e-01, 5.986e-01, -5.156e-01, 3.681e-01, -1.661e-01, 3.987e-02, -3.905e-03),
    (0.625, 0.248, None, -5.14, -2.72e-01, 2.579e-01, -1.953e-01, 9.881e-02, -3.148e-02, 5.587e-03, -4.136e-04),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.664, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd, angles):
    lens = Optic("US10209485B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {"surface_type": "even_asphere", "conic": conic,
                     "coefficients": [0.0, *terms]}  # starts with r^2
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == 1,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, EPD, (0, HALF_FIELD))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number in (2, 3, 4):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1, (0,)).paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
