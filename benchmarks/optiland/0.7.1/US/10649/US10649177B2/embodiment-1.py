"""US10649177B2/embodiment-1: four-element miniature lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD = 34.4
EPD = 2.596 / 2.05

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (INF, -0.14, None),
    (1.08768, 0.491, (1.544, 56), 0.365, -7.89e-02, -2.19e-01, 7.16e-01, -6.85e+00, 2.22e+01, -4.25e+01, 2.93e+01),
    (-4.95472, 0.048, None, -145, 2.95e-02, -1.31e+00, 4.65e+00, -1.56e+01, 3.07e+01, -3.3e+01, 1.56e+01),
    (-9.372, 0.25, (1.661, 20.4), 11.9, 4.23e-01, -1.39e+00, 4.24e+00, -2.06e+01, 9.46e+01, -2.18e+02, 1.91e+02),
    (3.16985, 0.4, None, -18.2, 7.07e-01, -6.72e+00, 7.41e+01, -4.6e+02, 1.61e+03, -2.98e+03, 2.25e+03),
    (-1.70699, 0.633, (1.544, 56), -39.1, -8.96e-01, 1.88e+00, -5.24e+00, 1.25e+01, -3.09e+01, 6.27e+01, -6.87e+01),
    (-0.74546, 0.093, None, -2.93, -8.29e-02, -2.19e+00, 1.16e+01, -2.98e+01, 4.26e+01, -3.12e+01, 9.1e+00),
    (8.83076, 0.364, (1.535, 56.1), -2200, -6.82e-01, 1.02e+00, -8.44e-01, 4.95e-01, -1.99e-01, 4.59e-02, -4.27e-03),
    (0.81025, 0.3, None, -7.15, -3.75e-01, 4.24e-01, -3.48e-01, 1.78e-01, -5.61e-02, 9.88e-03, -7.17e-04),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.366, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, epd, angle=0.0):
    lens = Optic("US10649177B2/embodiment-1")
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
for number in range(1, 5):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = value(build(ROWS[first : first + 2], 0.1).paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
