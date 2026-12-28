"""US12085693B2/example-4: six-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
EPD = 0.93 / 4  # F-number not given: F/4, no expected value depends on it
HALF_FIELD = 82.5

A = (1.55, 56.1)
ROWS = [  # radius, thickness, glass, K, A4 to A12
    (5.1947, 0.2735, (1.54, 55.9), 6.9583, 0, 0, 0, 0, 0),
    (0.8764, 0.4964, None, -0.5518, 6.4486e-03, 8.5476e-02, 0, 0, 0),
    (2.564, 0.2071, A, 6.7437, -5.7288e-01, 3.8785e-01, -3.8428e-02, -1.8778e-01, -4.8017e-19),
    (1.3513, 0.2094, None, 4.2689, -2.2557e-01, 1.3383e+00, -2.0807e+00, 9.355e+00, -2.9518e-20),
    (-10.9468, 1.0098, (1.81, 46.6)),
    (-1.3288, -0.0725, None),
    (INF, 0.0945, None),
    (1.2811, 0.4996, A, -1.22, 3.8657e-02, -7.6026e-02, 4.2342e-01, -7.2253e-01, -3.0234e-20),
    (-1.144, 0.022, None, 0.2541, -8.3376e-02, 9.5725e-01, -1.4862e+00, 1.0355e+00, -2.9838e-20),
    (-1.8536, 0.2149, (1.67, 20.4), -30.9966, -1.8455e-01, 5.7499e-01, -2.4403e+00, 3.292e+00, -2.9991e-20),
    (1.8427, 0.1422, None, 2.3453, 3.422e-01, -9.3028e-03, -1.5429e+00, 1.9658e+00, -2.9318e-20),
    (1.3189, 0.3282, A, -13.3112, -2.9788e-01, 3.4869e-01, 4.7714e-02, -4.8604e-01, -3.6599e-20),
    (2.0355, 0.1786, None, -21.3745, -3.9058e-01, 2.4138e-01, -6.3265e-02, -3.5567e-02, -5.7854e-20),
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.5449, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop):
    lens = Optic("US12085693B2/example-4")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS, 7)
lens.ray_tracer.set_aiming("robust")
out = {"f": value(lens.paraxial.f2())}
for number, first in enumerate((1, 3, 5, 8, 10, 12), start=1):  # front surface
    element = build(ROWS[first - 1 : first + 1], 1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
