"""US11460664B2/embodiment-1: miniature camera lens, 7 elements, 3.971 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.971 / 2.02
HALF_FIELD = 36.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.22, None),  # 1: stop
    (1.985, 0.407, (1.5445, 55.99)),
    (4.625, 0.215, None),
    (6.374, 0.268, (1.713, 53.87)),
    (7.013, 0.3, None),  # 5
    (-1.791, 0.22, (1.6713, 19.24)),
    (-2.6, 0.02, None),
    (3.851, 0.434, (1.5445, 55.99)),
    (-10.047, 0.851, None),
    (17.614, 0.307, (1.713, 53.87)),  # 10
    (21.11, 0.077, None),
    (2.119, 0.245, (1.5445, 55.99)),
    (4.045, 0.519, None),
    (-6.727, 0.25, (1.5352, 56.12)),
    (2.441, 0.58, None),  # 15
    (INF, 0.21, (1.5163, 64.15)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15076, 2.1188e-02, 1.1594e-02, 1.4071e-02, 2.1592e-02, -3.1973e-02, 4.3395e-02, -2.6686e-02),
    3: (10.844, 1.7951e-02, 2.5061e-02, 4.0086e-02, -2.6256e-02, 5.5204e-02, -3.7377e-02, -6.4342e-02),
    4: (40.74, -1.0085e-01, 3.3297e-02, 2.5966e-02, -1.5695e-01, 2.0942e-01, -1.6384e-01, -1.8022e-02),
    5: (-214.9, -7.2547e-02, -9.9952e-02, 2.0616e-01, -4.2091e-01, 5.8019e-01, -4.6436e-01, 1.0207e-01),
    6: (-0.03553, -9.1982e-02, -5.2402e-02, 1.2006e-01, -8.2991e-02, -4.325e-02, 7.5895e-02, -1.0999e-01),
    7: (-0.1015, -6.0706e-02, 5.6762e-02, -1.8422e-02, 5.954e-02, -1.748e-01, 1.3658e-01, -3.4905e-02),
    8: (8.9597, -1.0319e-01, 1.3827e-01, -1.6206e-01, 1.0102e-01, -4.9784e-02, 2.7675e-02, -8.6747e-03),
    9: (0.0, -6.6069e-02, 4.6156e-02, -1.1709e-02, -4.0773e-03, 1.4267e-02, -1.2554e-02, 6.2453e-03),
    10: (-16.714, -7.7773e-02, 1.4704e-02, -3.2469e-02, 2.4944e-02, -1.0603e-02, 2.8872e-03, -4.072e-04),
    11: (100.86, -1.786e-01, 9.7798e-02, -4.2487e-02, 1.1101e-02, -5.1388e-04, -1.9602e-04, -6.1356e-06),
    12: (-5.7085, -8.6298e-02, -7.1956e-02, 5.4716e-02, -4.4947e-03, -1.2332e-02, 5.1518e-03, -5.8511e-04),
    13: (2.8491, 5.4023e-02, -2.2302e-01, 1.8424e-01, -8.4398e-02, 2.1927e-02, -2.9831e-03, 1.6263e-04),
    14: (8.1624, -2.4823e-01, 1.5881e-01, -3.9101e-02, 1.6522e-03, 1.194e-03, -2.4263e-04, 1.4511e-05),
    15: (-10.726, -1.7595e-01, 1.1673e-01, -4.8365e-02, 1.2238e-02, -1.8659e-03, 1.5887e-04, -6.0081e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460664B2/embodiment-1")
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
