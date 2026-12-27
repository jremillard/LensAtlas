"""US9939613B2/embodiment-4: miniature camera lens, 5 elements, 2.558 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.558 / 2.9
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.9222, 0.6, (1.72916, 54.7)),  # 1
    (6.705, 2.7, None),
    (-835.481, 0.84, (1.5346, 56.3)),
    (2.6692, 2.81, None),
    (11.0997, 3.09, (1.6345, 23.9)),  # 5
    (-8.8365, 0.45, None),
    (INF, 0.06, None),  # 7: stop
    (4.6888, 2.1555, (1.68893, 31.2)),
    (1.1645, 2.9075, (1.55332, 71.7)),
    (-3.9511, 4.2156, None),  # 10
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1000.0, 4.07645e-04, -3.7826e-07, -9.85094e-08, -1.33542e-08, -8.45609e-10, -7.49711e-12, -6.2543e-13),
    4: (-0.825858, 2.57983e-05, 2.23395e-04, 5.79271e-06, 3.72598e-06, 7.21702e-09, 0.0, 0.0),
    5: (-33.9245, 1.38898e-03, 1.2468e-04, -1.56215e-06, 4.29395e-06, 2.45888e-07, 0.0, 0.0),
    6: (1.10394, -8.14425e-04, 9.44115e-04, -3.93687e-05, 2.93378e-06, 5.03951e-08, -3.34428e-07, 5.75048e-07),
    8: (-2.5727, -9.82327e-04, 7.72242e-04, 1.89571e-04, -2.55084e-04, 1.39069e-04, 6.11709e-05, -4.97849e-05),
    9: (-0.939432, -7.58456e-03, 2.94691e-04, 9.79729e-04, -8.2644e-06, -3.64238e-05, 2.64487e-05, -8.11723e-06),
    10: (-1.90909, -1.11112e-03, 5.28479e-04, -1.2624e-04, -9.92121e-06, 2.82318e-06, 8.43271e-07, -3.14709e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939613B2/embodiment-4")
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
