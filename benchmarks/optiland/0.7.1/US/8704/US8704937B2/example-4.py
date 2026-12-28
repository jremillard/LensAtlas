"""US8704937B2/example-4: miniature camera lens, 4 elements, 2.957 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.957 / 2.8
HALF_FIELD = 38.885

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.07, None),  # 1: stop
    (3.358, 0.653, (1.5447, 56.15)),
    (-1.989, 0.389, None),
    (-1.253, 0.291, (1.63469, 23.87)),
    (-4.026, 0.248, None),  # 5
    (-52.273, 0.75, (1.5447, 56.15)),
    (-1.038, 0.252, None),
    (2.627, 0.416, (1.5447, 56.15)),
    (0.788, 1.11, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.6077, -1.1952e-01, -9.3187e-02, -1.2283e-01, -2.5081e-01, 0.0, 0.0),
    3: (2.8526, -1.1855e-01, -8.6994e-02, 2.8101e-01, -3.2919e-01, 0.0, 0.0),
    4: (-8.4242, -5.5746e-01, 8.9087e-01, -2.1025e-01, -4.7462e-01, 2.9481e-01, 0.0),
    5: (-16.683, -1.4123e-01, 2.4849e-01, -8.2334e-03, -1.2869e-01, 4.3011e-02, 0.0),
    6: (-90.0, -1.2128e-01, 1.7167e-01, -2.9794e-01, 2.7435e-01, -9.6374e-02, 0.0),
    7: (-3.2207, -1.4159e-01, 2.3199e-01, -3.1249e-01, 2.0824e-01, -4.7847e-02, 0.0),
    8: (-60.102, -1.6058e-01, 1.946e-03, 4.5282e-02, -2.8771e-02, 9.5274e-03, -1.6555e-03),
    9: (-4.1253, -1.5754e-01, 7.9929e-02, -3.1247e-02, 7.8572e-03, -1.1691e-03, 7.6183e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-4")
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
