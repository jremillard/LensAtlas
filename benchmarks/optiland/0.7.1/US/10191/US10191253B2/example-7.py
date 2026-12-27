"""US10191253B2/example-7: 13-element f/1.29 camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (848.636, 1.5, (1.48749, 70.23)),
    (26.057, 1.34, None),
    (30.008, 4.14, (2.001, 29.13)),
    (79.152, 0.4, None),
    (31.332, 3.61, (2.00069, 25.46)),
    (72.289, 1.5, (1.58144, 40.75)),
    (14.571, 10.23, None),
    (-26.712, 1.5, (1.85478, 24.8)),
    (34.227, 8.21, (1.6968, 55.53)),
    (-37.482, 0.2, None),
    (52.231, 5.56, (1.6968, 55.53)),
    (-44.033, 0.2, None),
    (30.054, 3.96, (1.43875, 94.93)),
    (169.005, 1.03, None),
    (INF, 2.9, None),  # stop
    (1643.12, 1.2, (1.7432, 49.34)),
    (24.933, 9.15, None),
    (-933.181, 3.97, (1.72916, 54.68)),
    (-31.002, 0.2, None),
    (22.554, 5.95, (2.001, 29.13)),
    (-178.529, 1.2, (1.85478, 24.8)),
    (17.042, 2.82, None),
    (59.139, 2.97, (1.72916, 54.68)),
    (-698.477, 11.56, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # K, A4, A6, A8
    16: (0.0, -1.06473e-05, 2.88989e-08, -8.90399e-12),
    17: (0.0, -2.82395e-06, 9.74767e-09, 1.85663e-12),
}


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 15,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 25.77 / 1.29)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=24.435)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
