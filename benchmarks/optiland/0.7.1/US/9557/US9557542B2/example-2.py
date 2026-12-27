"""US9557542B2/example-2: thirteen-element zoom lens at five positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [  # f, F-number, half field, d6, d12, d20, d24
    (14.91, 5.0, 41.3975, 0.5, 27.37, 2.0, 17.47),
    (23.85, 5.77, 25.6105, 3.68, 16.79, 3.56, 20.78),
    (38.75, 6.0, 15.701, 11.24, 9.82, 6.28, 19.04),
    (62.6, 6.14, 9.737, 18.08, 4.51, 7.36, 18.71),
    (102.85, 6.42, 5.9705, 24.32, 1.5, 2.0, 27.27),
]

ASPHERES = {  # K, A4, A6, A8
    9: (0, -1.0953e-04, -2.91177e-07, 5.65193e-10),
    12: (0, -1.29027e-04, -5.97794e-08, 1.59623e-09),
    14: (-0.399, -1.13338e-05, 2.0457e-07, -3.24281e-09),
    20: (0, 9.21418e-05, 4.1841e-07, 2.17524e-09),
    23: (0, 2.08035e-05, -1.68061e-08, -5.0984e-10),
}


def rows(d6, d12, d20, d24):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 26."""
    return [
        (38.008, 1.4, (1.84666, 23.78)),
        (28.779, 0.1, None),
        (28.768, 7.64, (1.497, 81.61)),
        (256.188, 0.1, None),
        (35.694, 3.26, (1.64, 60.08)),
        (100.342, d6, None),
        (128.319, 0.8, (1.91082, 35.25)),
        (11.417, 5.4, None),
        (282.386, 0.9, (1.85135, 40.1)),
        (95.936, 2.71, (1.94595, 17.98)),
        (-26.56, 0.8, (1.864, 40.58)),
        (64.586, d12, None),
        (INF, 1.0, None),
        (10.591, 4.09, (1.58313, 59.38)),
        (-84.334, 2.54, None),
        (19.558, 1.75, (1.497, 81.61)),
        (-21.089, 0.8, (1.90366, 31.32)),
        (10.407, 1.38, None),
        (13.255, 2.14, (1.8061, 40.92)),
        (-42.056, d20, None),
        (-2099.168, 0.8, (1.6968, 55.53)),
        (13.743, 2.0, None),
        (18.865, 1.62, (1.52542, 55.78)),
        (64.303, d24, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557542B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == 13,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{n}"] = value(lens.paraxial.f2())
    if n == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
