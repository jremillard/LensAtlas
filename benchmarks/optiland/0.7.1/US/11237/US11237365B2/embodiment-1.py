"""US11237365B2/embodiment-1: miniature camera lens, 6 elements, 3.43 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.43 / 2.4
HALF_FIELD = 42.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.162, None),  # 1: stop
    (1.979, 0.266, (1.5439, 55.95)),
    (2.296, 0.343, None),
    (-11.26, 0.456, (1.5439, 55.95)),
    (-1.883, 0.349, None),  # 5
    (-1.897, 0.659, (1.5439, 55.95)),
    (-1.247, 0.066, None),
    (-1.195, 0.25, (1.6713, 19.24)),
    (-6.615, 0.031, None),
    (-2.354, 0.445, (1.615, 25.92)),  # 10
    (-0.857, 0.395, None),
    (2.268, 0.317, (1.5672, 37.49)),
    (1.03, 0.47, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 1.401, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.942, 6.7163e-02, 8.41e-02, -1.5568e-01, 2.7807e-01, -5.8536e-02, 3.5116e-02, -1.387e-01, 0.0, 0.0),
    3: (0.0, 2.011e-01, 3.0181e-01, -6.8142e-01, 1.4833e+00, -1.4909e-01, 5.2959e-04, -1.8166e-04, 0.0, 0.0),
    4: (0.0, -1.0902e-01, -3.9522e-01, 7.627e-01, -1.8164e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.5062e-01, -1.6578e-02, -5.1151e-01, 7.0697e-01, -6.4195e-01, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.0321e-02, 1.8379e-01, -4.91e-01, 3.1656e-01, 1.7084e-01, -1.4638e-01, 0.0, 0.0, 0.0),
    7: (-0.069507, -4.2186e-01, 1.4146e+00, -2.0523e+00, 1.6119e+00, -7.4083e-01, 1.6606e-01, 0.0, 0.0, 0.0),
    8: (-0.18081, -9.9315e-01, 2.6658e+00, -3.5731e+00, 3.0779e+00, -1.5712e+00, 3.5543e-01, 0.0, 0.0, 0.0),
    9: (0.0, 2.3421e-02, -1.5598e+00, 3.3915e+00, -3.5407e+00, 2.1092e+00, -7.0168e-01, 1.0187e-01, 0.0, 0.0),
    10: (0.0, 7.2236e-01, -2.4112e+00, 4.1024e+00, -3.7984e+00, 1.4079e+00, 7.1046e-01, -1.0349e+00, 4.3805e-01, -6.6437e-02),
    11: (-1.6592, 1.6041e-01, 8.6266e-02, 4.0733e-02, -8.3262e-01, 1.3543e+00, -9.9591e-01, 3.7387e-01, -6.5768e-02, 3.6814e-03),
    12: (0.0, 2.0735e-01, -5.8157e-01, 4.9279e-01, -2.0912e-01, 2.2834e-02, 1.9159e-02, -9.4185e-03, 1.7361e-03, -1.1904e-04),
    13: (-1.5217, -6.0403e-02, -2.2357e-01, 2.8633e-01, -1.8607e-01, 7.4482e-02, -1.8962e-02, 2.9949e-03, -2.6832e-04, 1.0453e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11237365B2/embodiment-1")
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
