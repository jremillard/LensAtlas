"""US11520122B2/embodiment-2: miniature camera lens, 8 elements, 7.594 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.594 / 2
HALF_FIELD = 42.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.493, None),  # 1: stop
    (3.269, 0.375, (1.5444, 55.82)),
    (3.76, 0.374, None),
    (6.893, 0.436, (1.6449, 22.54)),
    (6.248, 0.076, None),  # 5
    (6.85, 0.985, (1.5444, 55.82)),
    (-9.477, 0.08, None),
    (15.275, 0.358, (1.6359, 23.82)),
    (7.528, 0.835, None),
    (37.051, 0.334, (1.6153, 25.94)),  # 10
    (25.0, 0.421, None),
    (6.165, 0.525, (1.661, 20.53)),
    (3.901, 0.496, None),
    (3.355, 1.268, (1.5661, 37.71)),
    (18.247, 1.639, None),  # 15
    (-5.246, 1.024, (1.64, 23.54)),
    (11.897, 0.264, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.168, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1585, -2.7109e-06, 6.8417e-04, -1.1518e-03, 1.2364e-03, -7.9557e-04, 2.93e-04, -6.2831e-05, 7.4022e-06, -3.9388e-07),
    3: (-1.0202, -2.6391e-03, -3.089e-03, 3.2691e-03, -2.7225e-03, 1.6565e-03, -6.5281e-04, 1.5434e-04, -1.9313e-05, 9.151e-07),
    4: (8.0629, -8.8993e-03, -1.2116e-02, 1.0418e-02, -5.3078e-03, 1.6929e-03, -2.8268e-04, 3.2273e-06, 6.7471e-06, -7.8894e-07),
    5: (-11.448, 3.1858e-02, -6.7516e-02, 6.7597e-02, -4.0659e-02, 1.5806e-02, -4.0324e-03, 6.586e-04, -6.3347e-05, 2.7854e-06),
    6: (9.5632, 3.0691e-02, -6.7066e-02, 6.3439e-02, -3.5734e-02, 1.2188e-02, -2.4616e-03, 2.5841e-04, -7.9451e-06, -4.6307e-07),
    7: (6.034, -8.1417e-03, -1.0294e-03, 2.0121e-03, -1.2328e-03, 4.8041e-04, -1.3311e-04, 2.4707e-05, -2.7519e-06, 1.3323e-07),
    8: (14.189, -3.8349e-03, -2.3426e-03, 3.5014e-03, -1.7088e-03, 4.5545e-04, -5.8897e-05, 4.5277e-07, 7.2907e-07, -5.7866e-08),
    9: (8.0712, 3.5087e-04, -2.835e-03, 2.1343e-03, -8.5012e-04, 1.3563e-04, 1.3632e-05, -8.9153e-06, 1.3111e-06, -6.8819e-08),
    10: (228.77, 1.1056e-02, -1.6939e-02, 5.5871e-03, -1.9581e-05, -7.4037e-04, 2.9771e-04, -5.7871e-05, 5.7935e-06, -2.3672e-07),
    11: (75.128, 1.8604e-02, -2.1523e-02, 7.773e-03, -1.3202e-03, -8.3838e-05, 8.6539e-05, -1.7483e-05, 1.6193e-06, -5.8338e-08),
    12: (-71.477, 1.0044e-02, -3.839e-03, 7.6068e-04, -1.1439e-04, 1.7114e-05, -3.4214e-06, 5.0454e-07, -3.8576e-08, 1.1482e-09),
    13: (-27.789, -1.0873e-02, 5.0967e-03, -1.9156e-03, 4.8693e-04, -8.2673e-05, 9.0329e-06, -6.0441e-07, 2.245e-08, -3.535e-10),
    14: (-10.202, -2.0997e-03, 1.3477e-04, -1.4738e-04, 2.3683e-05, -2.6533e-06, 2.0184e-07, -7.8285e-09, 9.3608e-11, 1.0562e-12),
    15: (-61.116, -6.7177e-05, -7.1928e-05, -4.6106e-05, 4.585e-06, -7.6596e-08, -9.1836e-09, 4.9898e-10, -8.8325e-12, 5.857e-14),
    16: (-0.37177, -1.1331e-02, 1.368e-03, -9.8408e-05, 9.3647e-06, -7.5731e-07, 3.679e-08, -1.0107e-09, 1.4863e-11, -9.285e-14),
    17: (2.7237, -7.5204e-03, 2.6161e-04, 1.2074e-05, -2.1398e-06, 1.2866e-07, -4.4638e-09, 9.2697e-11, -1.0449e-12, 4.6805e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11520122B2/embodiment-2")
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
