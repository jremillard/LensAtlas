"""US12392992B2/embodiment-2: eight-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 60.0
EPD = 4.856 / 1.63

L1 = L2 = (1.8061, 40.7)
L3 = L4 = (1.59282, 68.6)
L5 = L7 = (1.56732, 42.8)
L6 = (1.92286, 20.9)
L8 = (1.72916, 54.7)

ROWS = [  # radius, thickness, glass, k, A4 to A10
    (5.8672, 1.47, L1, 0.24254, -3.72448e-03, 3.6441e-07, 4.29785e-06, -1.4395e-07),
    (2.8763, 2.9491, None, -3.10503, 7.07333e-03, -1.05225e-03, 1.03201e-04, -3.17322e-06),
    (-5.3975, 4.0381, L2, 1.05412, -8.04282e-04, 6.37489e-05, 5.83983e-06, -5.99813e-08),
    (-6.9947, -0.0528, None, 0, 2.22241e-04, 2.22692e-05, 2.0764e-07, 8.2234e-08),
    (INF, 0.5, None),
    (16.8571, 4.4811, L3),
    (-7.4748, 1.2091, None),
    (17.6446, 4.0878, L4),
    (-5.7392, 0.005, L5),
    (-5.7392, 0.6, L6),
    (-19.4034, 0.005, L7),
    (-19.4034, 1.4464, L8),
    (-12.5368, 5.255584, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392992B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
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
        is_stop=i == 5,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
