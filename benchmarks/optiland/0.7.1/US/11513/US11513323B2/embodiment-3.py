"""US11513323B2/embodiment-3: miniature camera lens, 8 elements, 8 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8 / 1.95
HALF_FIELD = 44.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.547, None),  # 1: stop
    (3.548, 1.151, (1.545, 55.81)),
    (5.365, 0.287, None),
    (9.862, 0.23, (1.6701, 19.39)),
    (7.332, 0.032, None),  # 5
    (8.303, 0.741, (1.545, 55.81)),
    (-5.397, 0.03, None),
    (32.365, 0.26, (1.6701, 19.39)),
    (7.812, 0.975, None),
    (176.966, 0.361, (1.661, 20.53)),  # 10
    (19.222, 0.32, None),
    (35.221, 0.506, (1.661, 20.53)),
    (12.74, 0.431, None),
    (5.089, 1.62, (1.6701, 19.39)),
    (12.302, 1.316, None),  # 15
    (-5.123, 0.44, (1.545, 55.81)),
    (19.747, 0.375, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.79458, 1.0212e-03, -1.5418e-03, 1.4922e-03, -1.0748e-03, 4.4303e-04, -1.1094e-04, 1.5768e-05, -1.0925e-06, 2.2529e-08),
    3: (-1.5224, -3.2439e-03, 1.5683e-03, -3.6213e-03, 2.0429e-03, -5.514e-04, -1.868e-05, 5.1574e-05, -1.0912e-05, 7.0411e-07),
    4: (8.7869, -2.9126e-02, 1.5317e-02, -1.7599e-02, 1.1524e-02, -4.3885e-03, 1.031e-03, -1.3736e-04, 8.0423e-06, -4.5704e-08),
    5: (-96.471, -3.7981e-02, 4.6544e-02, -3.3201e-02, 8.2315e-03, 3.0853e-03, -2.7802e-03, 8.4014e-04, -1.2152e-04, 6.9975e-06),
    6: (12.417, -5.9512e-02, 7.146e-02, -4.6223e-02, 1.2612e-02, 1.4621e-03, -2.2256e-03, 7.0285e-04, -1e-04, 5.4706e-06),
    7: (-8.0992, 3.1349e-02, -3.7201e-02, 2.6943e-02, -1.3852e-02, 4.377e-03, -7.1172e-04, 1.5697e-05, 1.2257e-05, -1.3072e-06),
    8: (82.306, 3.1965e-02, -2.3661e-02, 1.0234e-02, -2.5454e-03, -1.9077e-04, 4.0566e-04, -1.3286e-04, 1.9136e-05, -1.0678e-06),
    9: (-11.122, 1.1598e-03, 7.2072e-03, -9.0694e-03, 5.8311e-03, -2.43e-03, 6.7634e-04, -1.1882e-04, 1.1743e-05, -4.9534e-07),
    10: (-556.33, -6.6345e-03, -1.3603e-02, 8.7564e-03, -2.932e-03, 2.7788e-04, 1.4116e-04, -5.6957e-05, 8.4349e-06, -4.6813e-07),
    11: (-149.53, 6.4061e-03, -2.2007e-02, 1.3554e-02, -5.5958e-03, 1.5092e-03, -2.672e-04, 2.9894e-05, -1.9378e-06, 5.7957e-08),
    12: (7.6278, -1.3321e-03, -2.4533e-03, 2.4185e-03, -1.4592e-03, 4.807e-04, -9.8143e-05, 1.2163e-05, -8.5187e-07, 2.6456e-08),
    13: (9.0432, -3.7316e-02, 1.372e-02, -3.9142e-03, 6.9003e-04, -6.2963e-05, -3.8021e-07, 6.4907e-07, -5.2869e-08, 1.3718e-09),
    14: (-33.93, -1.6897e-03, -6.4079e-03, 2.7262e-03, -8.1942e-04, 1.5375e-04, -1.7418e-05, 1.1662e-06, -4.2505e-08, 6.4918e-10),
    15: (4.6613, -1.6352e-03, -9.1759e-04, 6.6757e-05, 2.8332e-06, -1.0455e-06, 1.0072e-07, -4.8986e-09, 1.2067e-10, -1.194e-12),
    16: (-0.68986, -4.7569e-03, 4.6771e-04, -1.8382e-05, 1.236e-06, -9.0055e-08, 3.9585e-09, -9.8919e-11, 1.3239e-12, -7.4319e-15),
    17: (6.6198, -8.5884e-03, 3.9288e-04, -3.8686e-05, 6.0143e-06, -4.706e-07, 1.9353e-08, -4.388e-10, 5.2292e-12, -2.5712e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11513323B2/embodiment-3")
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
