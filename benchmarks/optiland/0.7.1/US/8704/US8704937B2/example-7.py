"""US8704937B2/example-7: miniature camera lens, 4 elements, 2.535 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.535 / 2.8
HALF_FIELD = 44.579

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.092, None),  # 1: stop
    (6.031, 0.53, (1.5447, 56.15)),
    (-2.083, 0.438, None),
    (-1.454, 0.23, (1.63469, 23.87)),
    (125.535, 0.05, None),  # 5
    (11.893, 0.961, (1.5447, 56.15)),
    (-0.922, 0.05, None),
    (0.976, 0.4, (1.5447, 56.15)),
    (0.546, 1.373, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-53.418, -1.5314e-01, 1.2338e-01, -1.2635e+00, 1.9425e+00, 0.0, 0.0),
    3: (3.9305, -1.1838e-01, -8.6798e-02, 2.7931e-01, -1.5761e-01, 0.0, 0.0),
    4: (-21.904, -7.5775e-01, 8.3104e-01, 1.2245e-02, -2.8656e-01, 1.4898e-02, 0.0),
    5: (-90.0, -2.5978e-01, 2.371e-01, 2.7824e-02, -1.1726e-01, 2.4754e-02, 0.0),
    6: (90.0, -1.8336e-01, 3.7154e-01, -3.6666e-01, 2.1927e-01, -6.1543e-02, 0.0),
    7: (-2.0701, -1.3205e-01, 2.5582e-01, -2.9782e-01, 2.2015e-01, -5.688e-02, 0.0),
    8: (-6.6714, -6.9521e-02, -4.2778e-02, 5.4614e-02, -2.7266e-02, 7.4122e-03, -9.931e-04),
    9: (-2.7099, -1.546e-01, 8.6956e-02, -3.5678e-02, 9.5859e-03, -1.4857e-03, 9.2969e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-7")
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
