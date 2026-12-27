"""US11366291B2/embodiment-5: miniature camera lens, 3 elements, 1.8 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.8 / 2.44
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.002, None),  # 1: stop
    (0.999, 0.417, (1.5444, 55.82)),
    (-3.8, 0.264, None),
    (-0.672, 0.162, (1.686, 31.05)),
    (-1.984, 0.209, None),  # 5
    (0.757, 0.737, (1.5444, 55.82)),
    (1.515, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.024341, -3.03e-01, -1.2291e-01, -1.541e+01, -1.7898e+02, 7.5341e+03, -1.0218e+05, 6.9448e+05, -2.4292e+06, 3.4561e+06),
    3: (44.637, -7.7321e-01, -1.3284e+01, 3.2249e+02, -5.5719e+03, 6.0848e+04, -4.17e+05, 1.7448e+06, -4.0799e+06, 4.0806e+06),
    4: (0.46652, -1.8986e+00, -3.9518e+01, 1.4506e+03, -2.4204e+04, 2.5733e+05, -1.6877e+06, 6.5879e+06, -1.4071e+07, 1.2697e+07),
    5: (-4.7862, -3.3279e+00, -3.9897e+00, 4.0355e+02, -5.0006e+03, 3.5851e+04, -1.5297e+05, 3.7998e+05, -5.0711e+05, 2.8006e+05),
    6: (-8.9399, -1.4508e-01, -4.3986e+00, 2.6669e+01, -8.638e+01, 1.7683e+02, -2.3185e+02, 1.8764e+02, -8.5083e+01, 1.6496e+01),
    7: (-0.43118, 8.5454e-02, -2.2368e+00, 5.852e+00, -8.6285e+00, 7.918e+00, -4.5611e+00, 1.596e+00, -3.0902e-01, 2.5293e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11366291B2/embodiment-5")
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
