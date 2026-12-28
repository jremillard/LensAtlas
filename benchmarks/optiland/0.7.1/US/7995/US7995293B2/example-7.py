"""US7995293B2/example-7: four-element wafer-level camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

A = (1.514, 56.5)
B = (1.571, 34.9)
S = (1.52, 62)

ROWS = [  # radius, thickness, glass, k, A4 to A14
    (0.932, 0.35, A, -0.59157, -2.0813e-01, 5.0024e+00, -4.3352e+01, 2.1352e+02, -5.5557e+02, 5.9112e+02),
    (INF, 0.4, S),
    (INF, 0.07, A),
    (3.829, 0.27, None, -1.0621, 3.5505e-01, -6.8457e+00, 5.4226e+01, -1.5241e+02, -1.151836049e+02, 8.600178172e+02),
    (-6.783, 0.21, B, -26.623, -7.5482e-01, 4.3037e+00, -4.1606e+01, 2.1062e+02, -5.7411e+02, 5.8406e+02),
    (INF, 1.1, S),
    (INF, 0.3, B),
    (5.538, 0.1, None, 6.2791, -3.3335e-02, 1.5084e-02, -6.5061e-02, 3.2347e-02, -5.190423e-03, 0),
    (INF, 0.5, (1.507, 63.4)),
    (INF, -0.050033, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US7995293B2/example-7")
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
            is_stop=i == 2,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", 2.54 / 2.88)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS).paraxial.f2())}
# Cut after surface 8, the last curved one: the paraxial focus is the back focus in air.
y, u = build(ROWS[:8]).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
print(json.dumps(out))
