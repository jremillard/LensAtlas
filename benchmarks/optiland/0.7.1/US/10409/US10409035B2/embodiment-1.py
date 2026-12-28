"""US10409035B2/embodiment-1: miniature camera lens, 6 elements, 4.438 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.438 / 2.2
HALF_FIELD = 41.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.908, 0.472, (1.713, 53.87)),
    (6.476, 0.047, None),
    (6.694, 0.263, (1.6448, 22.44)),
    (3.158, 0.396, None),  # 5
    (-17.634, 0.679, (1.5439, 55.95)),
    (-5.229, 0.299, None),
    (-4.276, 0.325, (1.6355, 23.97)),
    (-11.056, 0.362, None),
    (3.379, 0.536, (1.5352, 56.12)),  # 10
    (-10.189, 0.83, None),
    (-1.441, 0.286, (1.5352, 56.12)),
    (-8.799, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.141, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.39066, 4.1718e-03, -4.317e-03, -1.6906e-02, 1.7091e-03, -9.7987e-03, 4.1598e-03, -7.1962e-03),
    3: (15.487, -1.282e-01, 9.1751e-02, -3.5604e-02, -3.5067e-02, 7.3201e-03, 5.2374e-03, -3.2451e-03),
    4: (30.955, -1.547e-01, 1.8813e-01, -5.5901e-02, -2.6276e-02, 6.0486e-03, 9.8018e-03, -4.1997e-03),
    5: (5.4579, -3.492e-02, 7.2044e-02, -2.662e-02, 2.0619e-02, -3.2301e-02, 4.1918e-02, -2.2469e-02),
    6: (0.0, -7.0605e-02, -1.3936e-02, -1.4184e-02, -1.3235e-02, 3.2439e-02, -2.036e-02, 1.7722e-02),
    7: (-23.642, -6.9702e-02, -1.7774e-02, 9.2769e-03, 6.0764e-03, -1.2872e-02, 9.5189e-03, -1.1046e-03),
    8: (-36.346, -1.2859e-01, 7.1307e-02, -1.3716e-02, -2.4622e-04, 2.4961e-03, -1.2938e-03, 1.1187e-04),
    9: (-22.324, -1.2068e-01, 5.9784e-02, -1.2485e-03, -2.1379e-03, -3.2283e-04, 1.1395e-04, -1.2564e-06),
    10: (-2.6439, -6.3694e-02, 1.8483e-03, 2.1401e-04, -9.5535e-04, 5.7692e-04, -1.9453e-04, 2.0749e-05),
    11: (0.0, 3.1278e-02, -3.0791e-02, 9.0634e-03, -1.5763e-03, 1.6913e-04, -1.6986e-05, 9.8596e-07),
    12: (-1.7111, 2.2054e-02, -1.5704e-02, 5.8172e-03, -9.9032e-04, 8.964e-05, -4.2319e-06, 8.3894e-08),
    13: (-16.925, 4.5323e-03, -8.3365e-03, 2.6494e-03, -5.1183e-04, 5.2722e-05, -2.6553e-06, 5.9635e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409035B2/embodiment-1")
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
