"""US11287614B2/embodiment-2: miniature camera lens, 6 elements, 3.612 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.612 / 1.87
HALF_FIELD = 41.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.059, None),  # 1: stop
    (4.408, 0.292, (1.5463, 55.82)),
    (-29.867, 0.058, None),
    (2.158, 0.251, (1.6782, 19.24)),
    (1.857, 0.35, None),  # 5
    (18.372, 0.605, (1.5467, 55.82)),
    (17.568, 0.049, None),
    (5.724, 0.288, (1.6782, 19.24)),
    (4.896, 0.239, None),
    (5.662, 0.496, (1.5467, 55.82)),  # 10
    (-1.605, 0.448, None),
    (4.653, 0.428, (1.5461, 56.03)),
    (1.051, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.86, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.6539, -5.7169e-03, -1.0531e-02, -1.2472e-01, 3.0647e-01, -3.4391e-01, 1.6375e-01, -2.5836e-02),
    3: (-637.34, -1.8132e-01, 3.9768e-01, -5.1648e-01, 3.477e-01, -1.3889e-01, 4.2099e-02, -1.1418e-02),
    4: (-3.7026, -3.3545e-01, 5.3192e-01, -4.7122e-01, 6.1916e-02, 2.3141e-01, -4.6415e-02, -4.8887e-02),
    5: (-3.1644, -2.4957e-01, 3.2477e-01, -6.7779e-01, 1.625e+00, -2.2756e+00, 1.6083e+00, -2.9715e-01),
    6: (283.72, -5.8199e-02, -1.3495e-01, 2.9104e-01, -8.6439e-01, 1.5552e+00, -1.4357e+00, 4.7139e-01),
    7: (-11190.0, -3.5307e-01, -1.8279e-01, 1.1799e+00, -2.4601e+00, 2.4641e+00, -1.1712e+00, 1.9863e-01),
    8: (-280.6, -5.2565e-01, 1.815e-01, 1.0185e-01, 5.8003e-01, -1.9008e+00, 1.8771e+00, -6.0292e-01),
    9: (-42.6, -3.4304e-01, 2.7634e-02, 3.4886e-01, -4.0913e-01, 1.8086e-01, -3.3575e-02, 9.9721e-03),
    10: (16.303, -8.4559e-03, -1.5848e-01, -6.1279e-02, 3.2833e-01, -3.3096e-01, 1.4029e-01, -2.1592e-02),
    11: (-4.019, 3.5436e-02, -2.3415e-02, -1.0287e-01, 1.5007e-01, -7.6742e-02, 1.7864e-02, -1.6606e-03),
    12: (-104.53, -3.2184e-01, 1.3117e-01, 2.5278e-03, -1.465e-02, 4.2998e-03, -4.9236e-04, 1.3788e-05),
    13: (-5.3107, -1.7556e-01, 1.1736e-01, -4.9909e-02, 1.3854e-02, -2.4065e-03, 2.3571e-04, -9.8638e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287614B2/embodiment-2")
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
