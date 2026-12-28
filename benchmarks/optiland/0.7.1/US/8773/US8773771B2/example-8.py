"""US8773771B2/example-8: miniature camera lens, 4 elements, 3 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3 / 2.7
HALF_FIELD = 37.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (2.229, 0.64, (1.53368, 55.9)),
    (-1.48, 0.05, None),
    (-3.79, 0.44, (1.61421, 25.6)),
    (2.165, 0.44, None),  # 5
    (-3.256, 0.81, (1.53368, 55.9)),
    (-0.614, 0.11, None),
    (-8.994, 0.4, (1.53368, 55.9)),
    (0.772, 0.68, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.752, -9.23846e-02, -6.51163e-02, -2.62825e-01, 7.21874e-02, -8.47073e-03, 0.0, 0.0),
    3: (-11.875, -3.55736e-01, 3.54209e-01, -2.32499e-01, -2.17661e-02, 1.34921e-01, 0.0, 0.0),
    4: (-105.486, -2.26646e-01, 2.21163e-01, 3.13503e-01, -7.90071e-02, -1.60029e-01, 0.0, 0.0),
    5: (-15.234, 4.91755e-02, -7.37328e-02, 4.87899e-02, 4.03077e-02, -2.45237e-02, 0.0, 0.0),
    6: (1.209, -1.47938e-01, 3.52452e-01, -2.82518e-01, 6.19811e-02, -8.37973e-03, -1.01549e-02, -2.01662e-02),
    7: (-3.241, -2.88986e-01, 3.34359e-01, -1.0787e-01, 1.32379e-02, 9.38235e-04, 3.51121e-04, 4.1595e-04),
    9: (-6.93, -8.4653e-02, 2.09949e-02, -4.85174e-03, 4.52464e-04, -1.57481e-06, -1.59823e-06, -1.86998e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8773771B2/example-8")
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
