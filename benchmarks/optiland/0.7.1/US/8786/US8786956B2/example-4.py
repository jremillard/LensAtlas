"""US8786956B2/example-4: thirteen-element wide-angle zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 49.536

POSITIONS = {  # focal length, F-number, d6, d19, d21, d25
    1: (9.225, 3.6, 23.324, 1.6, 5.088, 1.997187),
    2: (12.728, 4.031, 11.212, 3.861, 7.819, 1.996071),
    3: (17.55, 4.6, 2.214, 7.736, 10.338, 1.994803),
}

ASPHERES = {  # K, A4, A6, A8, A10, A12, A14
    1: (0, 3.80764e-05, -2.19432e-07, 7.5158e-10, -1.96686e-12, 3.95921e-15, -4.30564e-18),
    2: (0, 1.25436e-05, -1.53983e-07, -1.32273e-09, 1.74663e-12, 2.24454e-14, -9.49444e-17),
    22: (0, -3.50645e-05, 3.9787e-07, -7.36462e-09, 6.81525e-11, -2.44075e-13, 0),
}


def rows(d6, d19, d21, d25):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 25."""
    return [
        (90.866, 2.6, (1.8086, 40.41)),
        (17.25, 7.148, None),
        (-48.312, 1.2, (1.618, 63.38)),
        (16.295, 3.62, None),
        (27.915, 3.486, (1.72825, 28.31)),
        (-167.542, d6, None),
        (19.775, 0.9, (1.84666, 23.78)),
        (10.918, 2.285, (1.59551, 39.23)),
        (-36.732, 2.867, None),
        (INF, 3.121, None),
        (-11.617, 2.368, (1.75211, 25.05)),
        (15.922, 3.523, (1.92286, 20.88)),
        (-16.944, 0.2, None),
        (377.249, 3.485, (1.49699, 81.47)),
        (-10.77, 0.8, (1.84666, 23.78)),
        (-21.579, 0.2, None),
        (43.274, 0.8, (1.90366, 31.31)),
        (12.509, 4.209, (1.49699, 81.47)),
        (-33.711, d19, None),
        (102.175, 0.8, (1.48749, 70.45)),
        (33.685, d21, None),
        (44.306, 2.223, (1.58313, 59.38)),
        (-512.317, 11, None),
        (INF, 3, (1.5168, 64.2)),
        (INF, d25, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US8786956B2/example-4")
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
            is_stop=i == 10,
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
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{p}"] = -value(y[-2]) / value(u[-2])
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
