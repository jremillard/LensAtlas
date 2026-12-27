"""US10967794B2/example-5: ten-element wide-angle zoom at two positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 72.0

POSITIONS = {  # focal length, F-number, d6, d17
    1: (2.3504, 3.0015, 3.253, 2.02),
    2: (4.4811, 3.78383, 0.3, 4.973),
}

ASPHERES = {  # K, A4, A6, A8, A10
    3: (0, -3.27472e-03, 4.49639e-04, -1.56421e-05, 3.34798e-08),
    4: (0, -3.59758e-03, 3.19579e-04, 1.88341e-06, 4.17795e-06),
    10: (0, -8.54935e-04, 4.91496e-04, -2.83361e-05, -8.00107e-05),
    18: (0, -2.53677e-02, 1.2447e-03, 1.55834e-04, -9.14708e-06),
    19: (0, -2.80105e-02, 1.84426e-03, 8.35264e-05, 5.03781e-07),
}


def rows(d6, d17):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 21."""
    return [
        (9.8494, 1, (1.8042, 46.5)),
        (3.6238, 2.6457, None),
        (-16.4751, 0.7, (1.8047, 41)),
        (3.331, 0.1494, None),
        (3.7163, 0.9625, (1.92286, 20.9)),
        (8.9555, d6, None),
        (4.6271, 0.688, (2.00069, 25.5)),
        (-64.73, 0.2677, None),
        (INF, 0.2677, None),
        (10.8236, 1.5476, (1.684, 31.3)),
        (-2.1089, 0.005, (1.56732, 42.8)),
        (-2.1089, 0.3, (2.00272, 19.3)),
        (5.7953, 0.3439, None),
        (11.95, 1.7317, (1.62041, 60.3)),
        (-3.6045, 0.2845, None),
        (5.6344, 1, (1.84666, 23.8)),
        (11.9495, d17, None),
        (39.5705, 0.8, (1.52996, 55.8)),
        (9.7258, 0.8524, None),
        (INF, 0.7, (1.5168, 64.2)),
        (INF, 0.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US10967794B2/example-5")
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
            is_stop=i == 9,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for p, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, HALF_FIELD_1 if p == 1 else 0.0)
    out[f"f_{p}"] = value(lens.paraxial.f2())
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
