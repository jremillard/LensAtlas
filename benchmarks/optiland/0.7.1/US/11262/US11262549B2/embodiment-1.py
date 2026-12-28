"""US11262549B2/embodiment-1: miniature camera lens, 7 elements, 6.525 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.525 / 1.9
HALF_FIELD = 30.975

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.665, 0.6, (1.5439, 55.95)),
    (4.796, 0.05, None),
    (3.537, 0.422, (1.5439, 55.95)),
    (3.908, 0.168, None),  # 5
    (6.984, 0.23, (1.7174, 29.5)),
    (3.542, 0.057, None),
    (2.911, 1.196, (1.5439, 55.95)),
    (-82.12, 0.605, None),
    (-6.391, 1.266, (1.6713, 19.24)),  # 10
    (-25.927, 0.214, None),
    (5.403, 1.423, (1.5672, 37.49)),
    (3.627, 0.401, None),
    (-4.213, 0.39, (1.7174, 29.5)),
    (-5.152, 0.001, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.5341e-03, -3.1824e-03, -1.0261e-03, -6.0454e-04, -6.5015e-06, 7.1729e-05, -7.7729e-06),
    3: (0.0, -2.981e-02, -4.3172e-03, 1.17e-03, -5.0598e-04, 5.8399e-04, -2.5198e-04, 3.4796e-05),
    4: (0.0, -2.5032e-02, 2.139e-04, 2.9762e-03, 1.2607e-03, -4.4521e-04, -4.7178e-05, 1.6376e-05),
    5: (0.0, -9.8894e-03, -4.1401e-03, 7.0855e-04, 2.164e-04, -1.379e-05, 2.9117e-05, -7.1371e-06),
    6: (0.0, 2.4423e-02, -4.7777e-02, 2.813e-02, -1.0553e-02, 2.8689e-03, -4.2222e-04, 2.2706e-05),
    7: (0.0, 5.6659e-02, -1.2776e-01, 1.081e-01, -5.3177e-02, 1.589e-02, -2.4524e-03, 1.2276e-04),
    8: (0.0, 2.741e-02, -8.836e-02, 7.1448e-02, -3.0069e-02, 5.4833e-03, 2.5674e-04, -1.7692e-04),
    9: (0.0, -3.57e-04, -8.7912e-03, 9.4256e-03, -9.4415e-03, 4.6633e-03, -1.1054e-03, 9.8553e-05),
    10: (0.0, -1.5652e-02, 8.5666e-03, -2.0165e-02, 1.6687e-02, -9.6055e-03, 2.9639e-03, -3.8486e-04),
    11: (0.0, -7.5697e-02, 5.9698e-02, -2.8051e-02, 7.8146e-03, -1.3249e-03, 1.2621e-04, -5.0309e-06),
    12: (-2.2305, -1.3827e-01, 7.7459e-02, -3.1357e-02, 8.1657e-03, -1.352e-03, 1.277e-04, -5.0369e-06),
    13: (0.0, -7.8373e-02, 2.9939e-02, -7.1956e-03, 1.0456e-03, -9.29e-05, 4.607e-06, -9.7882e-08),
    14: (0.0, 2.9653e-02, 5.2009e-05, -1.0053e-03, 2.017e-04, -1.9348e-05, 9.4129e-07, -1.8683e-08),
    15: (0.0, 5.2873e-02, -1.3816e-02, 2.1317e-03, -1.937e-04, 1.0266e-05, -2.9605e-07, 3.5967e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262549B2/embodiment-1")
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
