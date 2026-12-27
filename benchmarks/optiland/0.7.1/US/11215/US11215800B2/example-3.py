"""US11215800B2/example-3: miniature camera lens, 5 elements, 4.52 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.52 / 2.1
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.393, None),  # 1: stop
    (1.5973, 0.686, (1.544, 55.86)),
    (7.8452, 0.09, None),
    (-42.1442, 0.225, (1.661, 20.37)),
    (7.2386, 0.411, None),  # 5
    (13.7057, 0.29, (1.661, 20.37)),
    (14.4391, 0.45, None),
    (-5.0391, 0.506, (1.535, 55.66)),
    (-2.6193, 0.195, None),
    (INF, 0.391, (1.614, 25.58)),  # 10
    (INF, 0.201, None),
    (3.1799, 0.68, (1.535, 55.66)),
    (1.412, 0.206, None),
    (INF, 0.21, (1.535, 55.66)),
    (INF, 0.7142, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.08691488, 2.900701e-04, 1.767292e-02, -4.280766e-02, 4.429881e-02, -2.299799e-02, 0.0, 0.0),
    3: (0.0, -5.590985e-02, 3.731715e-02, -2.695803e-02, 2.424184e-02, -2.401954e-02, 6.655699e-03, 0.0),
    4: (0.0, -3.174105e-02, 1.128797e-01, -3.168308e-02, -3.370358e-02, 4.835805e-02, -1.260859e-02, 0.0),
    5: (7.166031, 2.242605e-03, 1.838752e-01, -2.832551e-01, 4.392181e-01, -3.832186e-01, 1.62096e-01, 0.0),
    6: (-3.313131, -1.562073e-01, 1.749317e-01, -7.270941e-01, 1.559096e+00, -1.950134e+00, 1.288203e+00, -3.421176e-01),
    7: (0.0, -1.258887e-01, 1.080638e-01, -3.290205e-01, 5.304595e-01, -4.832432e-01, 2.419529e-01, -4.898299e-02),
    8: (2.451565, -7.894265e-02, 1.704029e-01, -2.858814e-01, 2.522628e-01, -1.137403e-01, 2.558375e-02, -2.297868e-03),
    9: (-0.1690391, -6.449782e-02, 1.063921e-01, -1.704048e-01, 1.447889e-01, -5.960988e-02, 1.182025e-02, -9.133721e-04),
    10: (0.0, 1.403757e-01, -1.860364e-01, 7.366264e-02, -4.277695e-03, -6.464707e-03, 1.962869e-03, -1.735741e-04),
    11: (0.0, 1.643637e-01, -2.003133e-01, 1.05909e-01, -3.316423e-02, 6.090484e-03, -5.988586e-04, 2.42858e-05),
    12: (-0.2421334, -2.306327e-01, 8.754783e-02, -1.941706e-02, 2.789525e-03, -2.571735e-04, 1.385126e-05, -3.322408e-07),
    13: (-6.054585, -9.648951e-02, 3.690136e-02, -1.021706e-02, 1.924614e-03, -2.270378e-04, 1.466564e-05, -3.887795e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215800B2/example-3")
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
