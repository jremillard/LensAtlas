"""US10466442B2/embodiment-4: four-element infrared lens at 940 nm behind two plates. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
W = 0.94
OBJECT = 720.0
EPD = 3.24 / 2.27
HALF_FIELD = 10.1

L1 = L3 = L4 = 1.616  # index at 940 nm
L2 = 1.634

ROWS = [  # radius, thickness, index, k, A4 to A12
    (INF, 0.018, None),
    (INF, 0.312, 1.451),
    (INF, 0.018, None),
    (INF, 0.396, 1.508),
    (INF, 0.096, None),
    (1.158, 0.74, L1, -0.98211, 4.6021e-02, -9.2945e-03, 1.8658e-02, 0, 0),
    (-1.008, 0.096, None, -13.406, 2.7576e-01, -1.1648e-01, 4.8126e-02, 0, 0),
    (-0.846, 0.3, L2, -13.123, 5.8041e-01, -3.0638e-01, 9.8237e-02, 1.1202e-01, 0),
    (1.25, 0.319, None, 0.30934, -5.3284e-01, 2.773e+00, -5.788e+00, 4.3819e+00, 0),
    (0.611, 0.3, L3, -3.5495, -8.6162e-02, -3.338e+00, 1.1925e+01, -2.5154e+01, 0),
    (0.543, 0.709, None, -0.22348, -1.1634e+00, -1.8105e+00, 1.3649e+01, -3.9172e+01, 2.9825e-08),
    (-2.847, 0.536, L4, -80.775, -5.3588e-01, 1.9814e+00, -8.0464e+00, 2.3971e+01, -2.9047e+01),
    (-0.966, 0.24, None, -7.0637, -1.0104e+00, 2.4379e+00, -7.214e+00, 1.3214e+01, -1.0494e+01),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, distance=INF):
    lens = Optic("US10466442B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index, *shape) in enumerate(rows, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(W, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 1, EPD, OBJECT).paraxial.f2())}
for number, first in enumerate((5, 7, 9, 11), start=1):  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
