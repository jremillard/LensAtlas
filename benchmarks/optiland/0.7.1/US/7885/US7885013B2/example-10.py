"""US7885013B2/example-10: nine-element zoom at five positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 40.56

POSITIONS = {  # focal length, F-number, d3, d8, d14, d17
    1: (5.09, 3.24, 0.3, 15.75, 2.98, 4.59),
    2: (8.84, 4.3, 3.56, 11.28, 9.27, 3.47),
    3: (15.45, 5.17, 9.14, 7.52, 13.44, 4.02),
    4: (28.06, 5.65, 16.53, 4.79, 15.87, 4.24),
    5: (49.11, 6.02, 21.35, 1.64, 17.67, 3.91),
}

ASPHERES = {  # K, A4, A6, A8, A10, A12
    3: (0, 7.76723e-06, -5.17775e-09, -3.05628e-11, 3.05364e-13, -1.22198e-15),
    4: (0, 5.918e-05, -2.71411e-06, 2.98672e-08, -2.27323e-10, 0),
    5: (0, 2.01e-04, 7.54437e-06, -3.08734e-07, 1.5641e-08, -8.56105e-10),
    8: (0, -2.82631e-04, -6.23538e-06, 4.00871e-07, -1.47767e-08, 2.95296e-10),
    10: (0, -4.86039e-04, -8.24264e-06, 6.6118e-07, -7.89566e-08, 2.77593e-09),
    11: (0, 3.02859e-04, -7.10097e-06, 1.24832e-06, -1.31994e-07, 5.25802e-09),
    15: (0, 5.85e-05, -1.20206e-06, -7.7418e-28, 0, 0),
    16: (0, 2.70961e-05, -2.27806e-06, 3.88946e-28, 0, 0),
}


def rows(d3, d8, d14, d17):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 21."""
    return [
        (26.057, 0.9, (1.92286, 20.88)),
        (20.324, 3.8, (1.58913, 61.14)),
        (-90.043, d3, None),
        (-228.052, 0.8, (1.85135, 40.1)),
        (6.471, 3.38, None),
        (-49.444, 1.78, (1.94595, 17.98)),
        (-13.033, 0.7, (1.7432, 49.34)),
        (-200, d8, None),
        (INF, 0, None),
        (6.084, 3.32, (1.59201, 67.02)),
        (-14.229, 0.14, None),
        (8.776, 1.88, (1.497, 81.54)),
        (-6.821, 0.39, (1.61293, 37)),
        (4.07, d14, None),
        (22.34, 2.72, (1.52542, 55.78)),
        (-16.652, 0, None),
        (INF, d17, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US7885013B2/example-10")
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
    # Back focus in air: the lens cut after surface 16, the last one with power.
    front = build(rows(*spaces)[:16], focal / f_number)
    y, u = front.paraxial.marginal_ray()
    out[f"bf_{p}"] = -value(y[-2]) / value(u[-2])
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
