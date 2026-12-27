"""US8953256B2/embodiment-2: five-element miniature camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 4.113
F_NUMBER = 2.25
HALF_FIELD = 34.48

L1 = L4 = (1.5346, 56.16)
L2 = L3 = (1.6355, 23.91)
L5 = (1.5094, 55.87)
FILTER = (1.5168, 64.17)

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (1.845, 0.608, L1, 0.9842, -5.715e-02, 2.102e-02, -1.53e-01, 1.676e-01, -1.602e-01, 4.858e-02, 6.101e-03),
    (-4.393, 0.095, None, 0, 2.348e-02, -8.071e-02, 5.64e-02, -6.562e-02, 2.901e-02, 3.63e-02, -3.029e-02),
    (-2.102, 0.28, L2, 0, 3.012e-01, -3.507e-01, 3.163e-01, 7.621e-02, -4.525e-01, 4.78e-01, -1.844e-01),
    (-212.277, 0.101, None, 0, -8.405e-03, 1.011e-02, 1.695e-02, -1.728e-02, 7.311e-02, -4.959e-02, -7.202e-03),
    (1.388, 0.28, L3, 0, -3.014e-01, 1.13e-01, -3.377e-01, 4.988e-01, -2.576e-01, 2.886e-02, -2.165e-03),
    (1.583, 0.712, None, 0, -1.27e-02, -2.65e-01, 2.23e-01, 2.457e-02, -9.562e-02, 3.92e-02, -4.937e-03),
    (-2.469, 0.733, L4, 0, 2.622e-02, 3.26e-03, -3.201e-02, 1.373e-01, -1.82e-01, 1.071e-01, -2.652e-02),
    (-0.977, 0.08, None, -0.6299, 2.635e-01, -1.898e-01, 1.494e-01, -3.424e-02, 5.057e-04, -2.247e-03, 9.662e-04),
    (-10.894, 0.682, L5, 0, -5.715e-02, 9.641e-03, 1.923e-02, -1.11e-02, 2.512e-03, -2.322e-04, 2.142e-06),
    (1.378, 0.3, None, -8.705, -8.875e-02, 4.784e-02, -2.236e-02, 7.197e-03, -1.491e-03, 1.763e-04, -9.006e-06),
    (INF, 0.3, FILTER),
    (INF, 0.83, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, angles):
    lens = Optic("US8953256B2/embodiment-2")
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, 2, FOCAL / F_NUMBER, (0, HALF_FIELD))
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number in (1, 2, 4):
    first = 2 * number - 2  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1, (0,))
    out[f"f_element{number}"] = value(element.paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
