"""US10551593B2/table-3: wide-angle lens, 7 elements, 1.94 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.94 / 2
HALF_FIELD = 75.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.197, 1.0, (1.525, 56.282)),  # 1
    (3.378, 1.754, None),
    (-6.312, 0.55, (1.525, 56.282)),
    (16.978, 0.413, None),
    (4.69, 1.334, (1.636, 23.972)),  # 5
    (35.398, 0.236, None),
    (-14.353, 1.614, (1.847, 23.778)),
    (-3.719, 0.3425, None),
    (INF, 0.3425, None),  # 9: stop
    (-11.729, 0.6, (1.923, 18.897)),  # 10
    (3.3, 2.357, (1.697, 55.532)),
    (-3.617, 0.1, None),
    (6.402, 1.593, (1.525, 56.282)),
    (-44.653, 0.16, None),
    (INF, 0.4, (1.517, 64.167)),  # 15
    (INF, 2.6, None),
    (INF, 0.4, (1.517, 64.167)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.4698e-03, -1.7776e-04, 4.3759e-06, -6.0374e-08, 4.1562e-10),
    2: (0.0, -2.1379e-02, 2.7285e-03, -1.2935e-04, 5.4697e-07, 1.357e-10),
    3: (2.37061789, 2.2603e-02, -3.5598e-03, 3.0887e-04, -8.3077e-06, 9.9753e-09),
    4: (21.10491474, 1.0533e-01, -2.0386e-02, -1.6181e-04, 3.1738e-04, -4.1357e-08),
    5: (3.152173374, 4.3596e-02, -1.9481e-02, 3.3988e-03, -4.8219e-04, 4.9754e-07),
    6: (98.98992138, 1.7986e-02, -4.3751e-03, 1.623e-03, -5.2264e-04, 2.7538e-07),
    13: (-0.101293929, 1.4683e-03, -1.0365e-03, 1.4882e-04, -6.2329e-06, -4.5682e-09),
    14: (-98.98823176, 6.0123e-03, -1.9094e-03, 1.9656e-04, -6.4506e-06, 7.6247e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551593B2/table-3")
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
