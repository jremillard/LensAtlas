"""US11874442B2/table-1: wide-angle lens, 5 elements, 1.908 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.908 / 2.22
HALF_FIELD = 61.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.149, None),  # 1: stop
    (-3.386, 0.3, (1.5444, 55.82)),
    (5.466, 0.805, None),
    (2.279, 0.727, (1.5444, 55.82)),
    (-2.096, 0.194, None),  # 5
    (4.811, 0.223, (1.67, 19.39)),
    (2.509, 0.266, None),
    (-45.465, 0.965, (1.5346, 55.69)),
    (-0.915, 0.072, None),
    (2.009, 0.477, (1.661, 20.53)),  # 10
    (0.748, 0.651, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.2774, 6.3247e-01, -1.0216e+00, 1.711e+00, -2.2527e+00, 2.1286e+00, -1.3606e+00, 5.5239e-01, -1.283e-01, 1.2981e-02),
    3: (1.843, 8.882e-01, -2.1726e+00, 1.0743e+01, -4.2422e+01, 1.1633e+02, -2.079e+02, 2.321e+02, -1.4665e+02, 3.9613e+01),
    4: (-30.203, 1.155e-01, 4.0456e+00, -7.704e+01, 7.5495e+02, -4.5835e+03, 1.7541e+04, -4.1223e+04, 5.4326e+04, -3.0747e+04),
    5: (4.4098, -2.5242e-01, 1.1083e+00, -9.0779e+00, 5.022e+01, -1.8134e+02, 4.2125e+02, -6.1496e+02, 5.1382e+02, -1.8715e+02),
    6: (-94.204, -2.3258e-01, -1.9707e+00, 1.5098e+01, -6.5209e+01, 1.7421e+02, -2.8344e+02, 2.6321e+02, -1.2067e+02, 1.8146e+01),
    7: (-5.5668, -1.1906e-01, -1.4224e+00, 9.1695e+00, -3.2177e+01, 7.1783e+01, -1.0167e+02, 8.8137e+01, -4.2569e+01, 8.7725e+00),
    8: (-99.765, 1.9578e-01, -8.0875e-01, 2.3507e+00, -4.4961e+00, 5.5126e+00, -4.288e+00, 2.0538e+00, -5.5487e-01, 6.4924e-02),
    9: (-2.0913, 1.9628e-01, -5.4414e-01, 8.6831e-01, -7.6174e-01, 3.8799e-01, -1.5457e-01, 7.337e-02, -2.7011e-02, 4.0832e-03),
    10: (-3.5261, -2.7184e-01, -4.3735e-02, 4.0069e-01, -5.4834e-01, 4.0929e-01, -1.9593e-01, 5.9529e-02, -1.0175e-02, 7.3074e-04),
    11: (-3.9544, -2.2976e-01, 2.0766e-01, -1.3598e-01, 6.0181e-02, -1.7894e-02, 3.4401e-03, -3.9604e-04, 2.3145e-05, -4.2551e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11874442B2/table-1")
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
