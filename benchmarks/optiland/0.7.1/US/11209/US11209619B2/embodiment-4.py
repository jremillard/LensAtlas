"""US11209619B2/embodiment-4: miniature camera lens, 3 elements, 2.191 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.191 / 2.2
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.067, None),  # 1: stop
    (1.293, 0.464, (1.5446, 56.04)),
    (108.454, 0.305, None),
    (-0.913, 0.158, (1.6614, 20.41)),
    (-1.121, 0.435, None),  # 5
    (1.039, 0.519, (1.5352, 56.12)),
    (1.149, 0.575, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-20.304, 1.2839e+00, -1.2545e+01, 1.1071e+02, -6.2417e+02, 1.9677e+03, -3.2447e+03, 2.2371e+03),
    3: (-995.36, -1.1468e+00, 1.273e+01, -1.5264e+02, 1.1778e+03, -5.3828e+03, 1.2672e+04, -1.1223e+04),
    4: (0.66734, -2.4032e+00, 2.6818e+01, -2.4804e+02, 1.799e+03, -7.2938e+03, 1.5786e+04, -1.4817e+04),
    5: (0.28559, -1.1299e+00, 2.5647e+00, 2.3713e+01, -1.4198e+02, 5.602e+02, -1.1627e+03, 8.6455e+02),
    6: (-4.8153, -2.7754e-01, -5.523e-02, 3.9195e-01, -3.1926e-01, 1.0108e-01, -9.0955e-03, -7.5401e-04),
    7: (-0.86872, -4.1545e-01, 6.1278e-02, 2.107e-01, -2.7059e-01, 1.5752e-01, -4.5628e-02, 5.187e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209619B2/embodiment-4")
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
