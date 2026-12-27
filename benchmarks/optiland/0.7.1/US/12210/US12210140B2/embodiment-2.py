"""US12210140B2/embodiment-2: six-element miniature lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD = 39.0
EPD = 3.258 / 2.4

ROWS = [  # radius, thickness, glass, k, A4 to A20
    (INF, -0.05, None),
    (2.372, 0.456, (1.5393, 52.29), -1.1417, -5.1147e-02, 2.3486e-01, -3.5579e+00, 2.5377e+01, -1.1389e+02, 3.2244e+02, -5.6256e+02, 5.5223e+02, -2.3314e+02),
    (-14.163, 0.283, None, -11.27, -1.362e-01, 3.0859e-01, -4.1559e+00, 2.8638e+01, -1.199e+02, 3.0708e+02, -4.7012e+02, 3.9437e+02, -1.3913e+02),
    (5.45, 0.3, (1.6586, 20.35), 2.7413, -2.0861e-01, 1.7726e-01, -4.6157e-01, 9.3103e-01, -6.1081e-01, -6.1914e-01, 1.0245e+00, 4.7436e-02, -3.8013e-01),
    (2.372, 0.187, None, -0.051601, -2.2633e-01, 3.5796e-01, -1.4319e+00, 4.8014e+00, -1.1723e+01, 1.9382e+01, -2.0275e+01, 1.2067e+01, -3.0733e+00),
    (5.922, 0.649, (1.5417, 50.35), 0.35912, -1.4164e-01, 2.6909e-01, -1.2409e+00, 4.0944e+00, -9.895e+00, 1.5836e+01, -1.5949e+01, 9.1718e+00, -2.263e+00),
    (-4.819, 0.215, None, 3.9691, -3.0203e-01, 7.0202e-01, -1.5162e+00, 1.9452e+00, -1.3806e+00, 3.2573e-01, 1.1191e-01, -2.2048e-02, -1.6806e-02),
    (-1.216, 0.3, (1.6713, 19.24), -0.01264, -4.0189e-01, 2.4245e+00, -6.4403e+00, 1.1003e+01, -1.2496e+01, 9.2838e+00, -4.2637e+00, 1.0809e+00, -1.0902e-01),
    (-1.94, 0.068, None, -0.22006, -5.227e-01, 1.9351e+00, -4.6124e+00, 7.5919e+00, -8.5906e+00, 6.4881e+00, -3.0971e+00, 8.4186e-01, -9.8933e-02),
    (2.765, 0.537, (1.5517, 44.39), -8.6863, 1.7615e-01, -4.4268e-01, 4.6124e-01, -2.3643e-01, -1.4139e-02, 7.0248e-02, -3.1117e-02, 5.7946e-03, -4.1596e-04),
    (-14.218, 0.023, None, 11.493, 4.8558e-01, -1.1567e+00, 1.5108e+00, -1.2403e+00, 6.5019e-01, -2.186e-01, 4.5683e-02, -5.3974e-03, 2.7565e-04),
    (0.922, 0.403, (1.557, 40.97), -4.3262, -3.3506e-01, -3.9414e-02, 2.4246e-01, -1.6651e-01, 5.5013e-02, -9.7138e-03, 8.5495e-04, -2.3749e-05, -7.9619e-07),
    (0.623, 0.329, None, -3.3306, -2.726e-01, 2.02e-01, -1.0038e-01, 3.1325e-02, -5.0773e-03, 1.7469e-05, 1.4058e-04, -2.1685e-05, 1.0833e-06),
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.64, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd, angle=0.0):
    lens = Optic("US12210140B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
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
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, EPD, HALF_FIELD)
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1).paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
