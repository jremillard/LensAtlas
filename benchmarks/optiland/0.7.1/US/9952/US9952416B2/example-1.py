"""US9952416B2/example-1: 15-element fast wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD = 45.685

ASPHERES = {  # K, A4 to A10
    3: (0, -5.731e-07, 7.04995e-10, -1.9707e-13, 2.503e-16),
    4: (-0.552, 0, 0, 0, 0),
    18: (0, 8.4121e-07, -6.2195e-10, 2.00464e-12, -4.10109e-17),
    19: (0, -2.3641e-07, -7.81928e-09, 9.23546e-12, -3.63943e-15),
    24: (0, 2.16711e-05, 2.40883e-08, 5.51538e-11, -1.85095e-13),
}

ROWS = [  # radius, thickness, glass
    (80.982, 1.55, (1.48749, 70.23)),
    (31.093, 11.04, None),
    (70.066, 2.06, (1.497, 81.61)),
    (23.874, 20.9, None),
    (-44.198, 2, (1.58267, 46.42)),
    (-364.034, 0.41, None),
    (121.274, 10, (1.84666, 23.78)),
    (-143.318, 4.33, None),
    (53.195, 8.29, (1.6968, 55.53)),
    (-49.889, 1.51, (1.80518, 25.42)),
    (231.869, 5.78, None),
    (-45.268, 1.52, (1.69895, 30.13)),
    (46.454, 8.54, (1.497, 81.61)),
    (-77.694, 0.4, None),
    (90.149, 8, (1.84666, 23.78)),
    (-78.759, 1.2, None),
    (INF, 6.06, None),
    (29.688, 9.46, (1.497, 81.61)),
    (155.316, 0.4, None),
    (32.436, 9.37, (1.43875, 94.93)),
    (-61.296, 1.5, (1.64769, 33.79)),
    (31.26, 4.02, None),
    (-106.774, 1.5, (1.88202, 37.22)),
    (543.118, 4.81, None),
    (54.28, 12.5, (1.43875, 94.93)),
    (-30.008, 5.54, None),
    (-41.745, 2, (1.68893, 31.07)),
    (-130.259, 6.91, None),
    (INF, 2.4, (1.51633, 64.14)),
    (INF, 1, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952416B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        is_stop=i == 17,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 24.48 / 1.41)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
out = {"f": value(lens.paraxial.f2())}
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
