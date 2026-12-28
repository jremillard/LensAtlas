"""US11209629B2/embodiment-1: miniature camera lens, 7 elements, 4.052 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.052 / 1.6
HALF_FIELD = 39.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.288, None),  # 1: stop
    (2.479, 0.373, (1.5473, 55.81)),
    (5.661, 0.211, None),
    (3.765, 0.54, (1.5473, 55.81)),
    (-8.338, 0.07, None),  # 5
    (-11.723, 0.254, (1.6464, 23.54)),
    (8.388, 0.281, None),
    (-5.735, 0.302, (1.5473, 55.81)),
    (-11.905, 0.151, None),
    (-20.877, 0.325, (1.8099, 40.89)),  # 10
    (-5.836, 0.315, None),
    (1.964, 0.345, (1.8099, 40.89)),
    (1.609, 0.416, None),
    (2.653, 0.766, (1.5473, 55.81)),
    (1.856, 0.409, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.022455, -3.0958e-02, 5.3768e-02, -1.2369e-01, 1.4221e-01, -7.3618e-02, 1.338e-02, 2.1695e-04, 1.285e-03, -7.1702e-04),
    3: (16.614, -3.3645e-02, -6.3374e-03, 2.3597e-02, 5.8765e-03, -4.4044e-03, -2.9421e-03, 4.1478e-04, -9.0115e-05, -1.0496e-04),
    4: (5.7576, -6.1955e-02, 3.6524e-02, 2.5479e-02, -5.2451e-02, 4.5841e-02, -9.8806e-03, -2.906e-02, 2.2118e-02, -4.461e-03),
    5: (-322.91, -5.2329e-02, 9.0804e-02, -1.6459e-01, 1.1943e-01, -4.5581e-02, 1.3636e-02, -3.2205e-03, -2.1385e-03, 1.7732e-03),
    6: (-956.99, 9.0475e-02, 2.6196e-02, -3.0807e-01, 3.0735e-01, -1.6492e-01, 1.0222e-01, -5.6675e-02, 1.9757e-02, -3.2658e-03),
    7: (37.277, 1.3324e-01, 4.0831e-02, -3.9838e-01, 5.139e-01, -3.4712e-01, 1.417e-01, -3.518e-02, 1.1989e-03, 4.1063e-03),
    8: (17.615, 4.0543e-02, 3.2173e-02, 1.703e-05, 2.1882e-04, -2.5511e-02, 3.8891e-03, 1.8308e-03, 3.0963e-03, 2.8474e-04),
    9: (20.849, -4.6518e-02, 8.7305e-02, -8.4304e-02, 2.4163e-02, 1.5691e-02, -1.6401e-02, 2.7704e-03, -2.8555e-04, 5.2676e-04),
    10: (100.79, 5.1753e-02, -2.6166e-02, -7.8841e-02, 1.2717e-01, -6.9535e-02, 7.7982e-03, 2.1614e-03, 1.9783e-03, -1.0429e-03),
    11: (6.228, 4.3354e-02, -8.3161e-02, 7.1688e-02, -3.6176e-02, 1.2766e-02, -1.7083e-03, -1.2854e-04, -1.4242e-04, 5.1996e-05),
    12: (-14.067, 2.4182e-02, -9.3054e-02, 5.8966e-02, -3.0848e-02, 7.2934e-03, -1.3001e-04, -1.2771e-05, -4.0912e-05, 4.3661e-06),
    13: (-11.899, 5.8083e-03, -3.6401e-02, 9.5319e-03, -8.9946e-04, -1.1721e-05, -1.258e-06, 1.4175e-06, 2.249e-07, -3.6199e-08),
    14: (-18.55, -1.9041e-01, 7.4203e-02, -1.4971e-02, 1.4513e-03, -2.5854e-05, -2.5091e-06, 2.6715e-07, -1.0597e-08, -1.0497e-08),
    15: (-0.62576, -2.0374e-01, 8.2538e-02, -2.7387e-02, 6.0489e-03, -8.319e-04, 6.5833e-05, -2.759e-06, 7.3989e-08, -2.636e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209629B2/embodiment-1")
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
