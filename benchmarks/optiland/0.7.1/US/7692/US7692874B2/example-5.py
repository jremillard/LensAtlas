"""US7692874B2/example-5: three-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 37.3
EPD = 3.71 / 2.8

L1 = L3 = (1.53071, 55.69)
L2 = (1.63493, 23.9)

ROWS = [  # radius, thickness, glass, K, A4 to A10
    (INF, 0.2, None),
    (3.324, 1.01, L1, -5.092, -5.50591e-02, -5.09238e-02, -7.58536e-02, 0),
    (-1.674, 0.54, None, -0.576, -8.24414e-02, -4.45512e-02, 5.35929e-02, -3.84535e-02),
    (-0.757, 0.66, L2, -1.012, 1.68277e-01, 1.10237e-01, -6.94271e-02, 1.40257e-02),
    (-1.327, 0.3, None, -0.99, 1.04031e-01, 5.26561e-02, -1.30418e-02, 0),
    (3.358, 1.5, L3, -17.986, 1.55583e-02, -3.08028e-02, 1.16072e-02, -1.74421e-03),
    (2.819, 0.49, None, -11.416, 1.13495e-03, -9.12222e-03, 1.80868e-03, -1.45708e-04),
    (INF, 0.55, (1.51633, 64.14)),
    (INF, 0.3, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US7692874B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],
            }  # starts with r^2
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            is_stop=i == 1,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
lens.ray_tracer.set_aiming("robust")
# Cut after surface 7, the last one with power: the paraxial focus is the back focus in air.
y, u = build(ROWS[:7]).paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
