"""US8625207B2/data-4: three-element wide-angle camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 39.0  # printed as -39; the image height is a magnitude
EPD = 3.47 / 2.8

L1 = L3 = (1.52559, 56.45)
L2 = (1.58393, 30.21)

ROWS = [  # radius, thickness, glass, k, A4 to A10
    (INF, 0.24, None),
    (2.323, 0.94, L1, 1.373, -6.48922e-02, -7.14622e-02, -3.64287e-02, 6.17409e-02),
    (-1.684, 0.25, None, 0, -4.68358e-02, 2.92909e-02, 2.90073e-02, -8.75951e-03),
    (-0.771, 0.48, L2, -1.002, 4.06561e-01, -1.21298e-02, -2.79473e-02, 3.67448e-03),
    (-1.418, 0.71, None, -0.959, 2.538e-01, 6.85022e-02, -5.74446e-02, 1.1539e-02),
    (1.647, 0.66, L3, -5.072, -2.83124e-02, -1.16295e-02, 3.75786e-03, -3.02246e-04),
    (1.42, 0.5, None, -4.453, -2.25374e-02, -7.90523e-03, 2.0471e-03, -1.94628e-04),
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.54, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US8625207B2/data-4")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
lens.ray_tracer.set_aiming("robust")
# Cut after surface 7, the last one with power: the back focus in air.
y, u = build(ROWS[:7]).paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
