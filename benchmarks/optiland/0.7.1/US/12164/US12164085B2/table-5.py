"""US12164085B2/table-5: miniature camera lens, 5 elements, 3.405 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.405 / 2.23
HALF_FIELD = 39.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.186, None),  # 1: stop
    (1.357, 0.542, (1.5444, 55.82)),
    (-35.146, 0.033, None),
    (45.164, 0.23, (1.661, 20.53)),
    (3.013, 0.399, None),  # 5
    (-5.413, 0.67, (1.5444, 55.82)),
    (-54.115, 0.224, None),
    (3.004, 0.482, (1.5444, 55.82)),
    (-1.992, 0.303, None),
    (-8.726, 0.348, (1.5346, 55.69)),  # 10
    (1.251, 0.438, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21288, -5.1244e-02, 3.9774e-01, -3.7259e+00, 2.0368e+01, -7.1461e+01, 1.5678e+02, -2.0909e+02, 1.5497e+02, -4.9218e+01),
    3: (-1000.0, -9.9397e-02, 3.0178e-01, -1.8236e+00, 1.6188e+01, -8.4026e+01, 2.3422e+02, -3.6897e+02, 3.1434e+02, -1.1383e+02),
    4: (1000.0, -1.2239e-02, 2.9544e-01, -3.8027e-02, 4.0925e+00, -3.7936e+01, 1.2586e+02, -2.1236e+02, 1.8983e+02, -7.3439e+01),
    5: (-27.195, 1.7559e-01, 6.8397e-01, -6.6434e+00, 4.8634e+01, -2.2154e+02, 6.1491e+02, -1.0101e+03, 9.072e+02, -3.45e+02),
    6: (15.196, -1.8507e-01, 3.2615e-01, -3.1641e+00, 2.1715e+01, -8.7222e+01, 2.0644e+02, -2.8943e+02, 2.25e+02, -7.4785e+01),
    7: (704.99, -2.9956e-01, 6.898e-02, -1.7912e-01, 1.1991e+00, -3.5707e+00, 5.6986e+00, -5.1494e+00, 2.4887e+00, -4.9646e-01),
    8: (-18.033, 1.0911e-01, -5.7448e-01, 1.3406e+00, -2.1284e+00, 2.1792e+00, -1.4581e+00, 6.0782e-01, -1.4007e-01, 1.342e-02),
    9: (0.038065, 4.3918e-01, -8.4691e-01, 1.3329e+00, -1.3387e+00, 8.3878e-01, -3.2979e-01, 7.9534e-02, -1.0773e-02, 6.2777e-04),
    10: (15.011, -1.8676e-01, -2.8259e-01, 6.7112e-01, -5.4247e-01, 2.4212e-01, -6.5636e-02, 1.0813e-02, -1.0012e-03, 4.0149e-05),
    11: (-6.9022, -1.7589e-01, 6.91e-02, 1.7884e-02, -3.463e-02, 1.7974e-02, -5.0739e-03, 8.3666e-04, -7.561e-05, 2.8902e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12164085B2/table-5")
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
