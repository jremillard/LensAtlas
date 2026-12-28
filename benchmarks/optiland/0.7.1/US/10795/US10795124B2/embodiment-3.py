"""US10795124B2/embodiment-3: miniature camera lens, 6 elements, 4.046 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.046 / 2.2
HALF_FIELD = 43.745

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.39, 0.333, (1.603, 65.44)),
    (6.409, 0.086, None),
    (2.556, 0.23, (1.6713, 19.24)),
    (2.168, 0.437, None),  # 5
    (-13.281, 0.23, (1.6713, 19.24)),
    (10.054, 0.05, None),
    (10.979, 0.57, (1.7725, 49.47)),
    (-5.372, 0.843, None),
    (24.48, 0.461, (1.5352, 56.09)),  # 10
    (-2.639, 0.864, None),
    (-1.954, 0.3, (1.5352, 56.09)),
    (6.687, 0.138, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.87349, 2.3158e-02, -1.2092e-03, 2.1029e-02, 4.2457e-03, -1.468e-02, 1.4446e-02, 0.0),
    3: (-122.59, 4.6431e-02, -1.6223e-02, 3.0948e-02, 2.84e-02, -1.8497e-02, -4.0887e-02, 4.3922e-02),
    4: (1.0455, -8.1629e-02, 3.3655e-02, 1.3709e-02, -1.8418e-02, -8.9455e-03, 5.4872e-03, 1.6026e-03),
    5: (0.0, -6.7558e-02, 2.3084e-03, 1.1694e-02, -5.2164e-03, -1.4002e-02, 2.8051e-03, 1.0565e-03),
    6: (0.0, -6.3605e-02, -3.1305e-02, 4.4213e-03, -6.1023e-03, -8.1658e-03, -8.6381e-04, 7.2835e-03),
    7: (55.653, -8.6267e-02, 2.6032e-02, 4.5759e-03, -1.2158e-02, 6.8646e-03, -1.5899e-03, 0.0),
    8: (20.055, -7.7263e-02, 3.8303e-02, -3.1282e-03, -6.8602e-04, 7.6903e-04, -2.0767e-04, 8.2176e-05),
    9: (-4.4568, -6.0234e-02, 2.1318e-03, -3.0737e-03, 4.0368e-03, -1.5067e-03, 1.2273e-04, 3.5049e-04),
    10: (78.757, -2.6292e-02, 5.1543e-03, -3.4057e-03, 1.4748e-04, 1.5077e-05, 1.5175e-05, -1.7869e-06),
    11: (-0.64967, 2.8082e-02, 6.0052e-03, -2.1365e-03, 2.2805e-04, -5.9911e-06, -5.3433e-07, 1.7375e-08),
    12: (-3.9653, -3.1272e-02, 6.779e-03, 1.0657e-04, -7.0297e-05, -5.5137e-06, 1.422e-06, -6.0635e-08),
    13: (3.5067, -3.0121e-02, 2.947e-03, -2.4536e-04, 7.6985e-06, -4.3309e-06, 7.7191e-07, -4.088e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10795124B2/embodiment-3")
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
