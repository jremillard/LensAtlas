"""US10712535B2/embodiment-3: miniature camera lens, 6 elements, 4.01 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.01 / 2.2
HALF_FIELD = 44.385

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (2.088, 0.361, (1.618, 63.33)),
    (5.212, 0.045, None),
    (3.459, 0.205, (1.8929, 20.36)),
    (3.161, 0.355, None),  # 5
    (-4.402, 0.21, (1.6713, 19.24)),
    (-14.777, 0.083, None),
    (5.959, 0.497, (1.5352, 56.09)),
    (-14.69, 0.78, None),
    (18.309, 0.721, (1.5352, 56.09)),  # 10
    (-1.85, 0.726, None),
    (-1.719, 0.25, (1.5352, 56.09)),
    (4.559, 0.196, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.25746, 2.8368e-03, 4.4092e-03, -1.4921e-02, 1.4202e-02, 1.9446e-03, -7.9172e-03, 4.5837e-03),
    3: (-55.472, -8.1684e-03, -7.7229e-03, 2.2095e-02, 1.0738e-02, -2.1563e-03, -1.1175e-02, 7.6191e-03),
    4: (-12.048, -3.7588e-02, -9.6335e-03, 2.8378e-02, 1.7125e-02, -4.3987e-03, -8.4011e-03, 1.2376e-03),
    5: (0.50287, -4.4268e-02, -3.0044e-02, 1.355e-02, 1.3393e-02, -1.6659e-03, -8.2269e-03, 5.1257e-03),
    6: (13.509, 6.8055e-03, -2.8653e-03, -7.577e-03, -1.0168e-03, -2.3392e-03, 1.1139e-03, 1.2604e-02),
    7: (95.0, -3.506e-02, 5.5701e-02, 1.4766e-02, -1.3465e-02, -3.0128e-04, -4.1911e-04, 1.5534e-03),
    8: (-39.533, -9.323e-02, 4.6875e-02, -7.2656e-04, -1.4727e-03, -2.6498e-04, -2.7253e-04, 1.0946e-04),
    9: (0.0, -5.9434e-02, -2.0022e-03, -5.9576e-03, 4.212e-03, 2.8739e-05, -1.8195e-04, 1.5845e-04),
    10: (63.286, -3.6263e-02, 1.0967e-02, -3.3205e-03, -3.9314e-05, 6.8798e-05, 6.1186e-07, 2.6548e-08),
    11: (-0.61121, 2.0382e-02, 6.1837e-03, -6.3567e-04, -4.0949e-06, -1.0869e-06, -4.1237e-08, -7.1181e-09),
    12: (-2.6907, -2.4669e-02, 5.163e-03, 1.4275e-04, -6.0002e-05, 1.4992e-06, -1.567e-09, 3.0212e-10),
    13: (0.7462, -3.3817e-02, 3.1593e-03, -1.7741e-04, 8.3951e-06, -5.8993e-06, 8.2576e-07, -3.3531e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712535B2/embodiment-3")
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
