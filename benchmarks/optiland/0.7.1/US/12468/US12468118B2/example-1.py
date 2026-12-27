"""US12468118B2/example-1: wide-angle lens, 15 elements, 9.347 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 9.347 / 1.77
HALF_FIELD = 49.8179

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.5241, 1.3, (1.8042, 46.5)),  # 1
    (11.4951, 2.8898, None),
    (10.1831, 2.5, (1.5338, 55.6)),
    (6.6667, 4.6172, None),
    (20.3566, 0.8, (1.497, 81.6)),  # 5
    (9.3296, 3.3755, None),
    (INF, 0.7, (1.59349, 67)),
    (8.6196, 0.01, (1.56732, 42.8)),
    (8.6196, 6.0, (1.5927, 35.4)),
    (-96.2175, 1.3482, None),  # 10
    (52.5474, 2.6593, (1.75211, 25)),
    (-144.266, 2.8, None),
    (INF, 1.9743, None),  # 13: stop
    (27.9431, 1.0, (2.001, 29.1)),
    (10.5308, 0.01, (1.56732, 42.8)),  # 15
    (10.5308, 6.1121, (1.497, 81.6)),
    (-20.1096, 0.2, None),
    (26.3044, 5.2209, (1.58575, 59.5)),
    (-15.6869, 1.201, None),
    (41.5013, 2.2119, (1.94595, 18)),  # 20
    (-187.3904, 0.01, (1.56732, 42.8)),
    (-187.3904, 0.6, (1.84666, 23.8)),
    (12.6474, 5.1035, None),
    (157.2184, 2.7252, (1.62299, 58.1)),
    (-29.5709, 10.43, None),  # 25
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.413601, -4.83155e-05, 9.17529e-08, -1.33747e-08, 1.42533e-10, -5.26229e-13),
    4: (-0.748255, -2.83442e-05, 9.67121e-07, -8.90069e-08, 1.25287e-09, -6.87122e-12),
    18: (0.0, -4.21347e-05, 1.05188e-08, -1.99866e-09, -8.71399e-12, 9.90029e-14),
    19: (0.0, 2.64024e-05, -4.74134e-07, -1.82935e-10, -5.27974e-12, -8.61303e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12468118B2/example-1")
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
