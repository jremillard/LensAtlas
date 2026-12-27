"""US7643219B2/example-3: eight-element zoom at five positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 3.35, 40.57, 0.3, 13.26, 4.26, 7.391386),
    2: (7.86, 3.79, 24.95, 4.74, 9.88, 6.23, 7.596386),
    3: (17.01, 5.23, 12.035, 9.73, 5.41, 13.75, 6.902541),
    4: (17.01, 5.23, 12.035, 9.73, 5.41, 13.75, 6.902541),
    5: (49.26, 5, 4.225, 22.08, 1.46, 13.69, 4.93462),
}

ASPHERES = {  # K, A4 to A10
    3: (0, 1.43757e-05, -1.3613e-08, 0, 0),
    4: (0, 1.21703e-03, -5.46492e-05, 1.04169e-06, -7.77129e-09),
    5: (0, 1.04613e-03, 3.25777e-05, -2.65926e-06, -1.84775e-08),
    8: (0, -4.17728e-04, -2.92962e-05, 4.40061e-07, -4.99489e-09),
    10: (0, -1.10207e-03, -2.77492e-05, -3.77816e-06, -7.30453e-08),
    11: (0, 9.87282e-04, -6.65232e-05, 2.56751e-06, -2.7458e-08),
    13: (0, -1.52619e-05, 8.16567e-05, 0, 0),
    15: (-2.836, 0, 0, 0, 0),
}


def rows(d3, d8, d13, d15):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 15."""
    return [
        (21.257, 0.8, (1.94595, 17.98)),
        (18.209, 3.85, (1.497, 81.54)),
        (-66.917, d3, None),
        (-22.219, 0.8, (1.76802, 49.24)),
        (5.481, 1.89, None),
        (74.445, 1.6, (1.94595, 17.98)),
        (-23.299, 0.6, (1.76802, 49.24)),
        (215.699, d8, None),
        (INF, 0.3, None),
        (4.226, 2.35, (1.497, 81.54)),
        (-16.223, 0.1, None),
        (5.044, 0.7, (2.0017, 20.64)),
        (3.439, d13, None),
        (-21.102, 1.6, (1.51825, 64.14)),
        (-8.879, d15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7643219B2/example-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    if name == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
