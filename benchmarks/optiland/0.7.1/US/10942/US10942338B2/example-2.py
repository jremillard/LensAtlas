"""US10942338B2/example-2: wide-angle lens, 5 elements, 1.76 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.76 / 2.3
HALF_FIELD = 60.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.3148, (1.535, 55.66)),  # 1
    (1.6542, 0.4688, None),
    (INF, 0.0011, None),  # 3: stop
    (4.048, 0.6778, (1.544, 55.86)),
    (-1.128, 0.05, None),  # 5
    (2.7971, 0.23, (1.661, 20.37)),
    (1.5654, 0.2015, None),
    (-7.5687, 0.8643, (1.535, 55.66)),
    (-0.6959, 0.2595, None),
    (7.6208, 0.31, (1.661, 20.37)),  # 10
    (0.899, 0.2156, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.6916, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.654379e-01, -3.818411e-01, 2.270034e-01, 1.666373e-02, -7.695727e-02, 0.0, 0.0),
    2: (0.0, 9.214608e-01, 1.987624e-01, 8.733486e-01, -2.371458e+00, 1.728032e+01, 0.0, 0.0),
    4: (0.0, -4.273832e-02, 8.005231e-01, -4.465986e+00, 7.433833e+00, 1.77e-14, 0.0, 0.0),
    5: (0.0, 2.126795e-02, -8.592728e-01, 2.534736e+00, -2.872225e+00, 1.7834e-12, 0.0, 0.0),
    6: (0.0, -3.234927e-01, -5.946656e-01, 2.750419e+00, -6.169858e+00, 7.708193e+00, -4.649151e+00, 0.0),
    7: (0.0, -3.218384e-01, 9.876335e-02, 8.165333e-02, -1.269022e-01, -8.947142e-04, 3.8571e-12, 0.0),
    8: (0.0, 1.037902e-01, 3.379147e-02, -9.341161e-03, -1.246479e-02, -2.401116e-02, 5.063288e-02, -2.125843e-02),
    9: (-2.669377, -5.325785e-02, -8.471565e-03, -4.795263e-02, 1.016441e-01, 2.429943e-03, 9.414709e-03, -1.319167e-02),
    10: (0.0, -1.27577e-01, -8.210974e-02, 3.659173e-03, 7.824618e-03, 3.90524e-03, 7.661677e-04, -5.847351e-04),
    11: (-6.588652, -1.27129e-01, 3.286294e-02, -1.019513e-02, 1.882715e-03, 2.137074e-04, -1.282882e-04, 8.277415e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10942338B2/example-2")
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
