"""US9939613B2/embodiment-5: miniature camera lens, 5 elements, 2.594 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.594 / 2.9
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.7287, 0.6, (1.72916, 54.7)),  # 1
    (6.6309, 2.3, None),
    (-229.6326, 0.84, (1.5346, 56.3)),
    (2.6839, 2.85, None),
    (10.9309, 3.09, (1.6345, 23.9)),  # 5
    (-8.711, 0.47, None),
    (INF, 0.0, None),  # 7: stop
    (5.8161, 2.4, (1.82115, 24.1)),
    (1.644, 2.95, (1.61881, 63.9)),
    (-4.1522, 4.355, None),  # 10
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1000.0, 4.0763e-04, -4.09635e-07, -1.02624e-07, -1.36542e-08, -8.51123e-10, -6.47434e-12, -4.26061e-13),
    4: (-0.826237, 2.25543e-05, 2.23243e-04, 5.83952e-06, 3.73936e-06, 9.83906e-09, 0.0, 0.0),
    5: (-33.8965, 1.39142e-03, 1.25248e-04, -1.38836e-06, 4.35285e-06, 2.65445e-07, 0.0, 0.0),
    6: (1.07958, -8.10132e-04, 9.49817e-04, -3.72019e-05, 3.00728e-06, -5.9996e-07, -7.14312e-07, 3.29022e-07),
    8: (-0.622451, -2.20975e-03, -1.71634e-05, 8.30452e-04, -2.37223e-04, -8.76248e-05, 1.00417e-05, 1.81446e-05),
    9: (-0.891638, -8.12343e-03, -5.92764e-04, 8.23238e-04, -1.63472e-04, 9.70445e-06, 6.349e-06, -1.16995e-06),
    10: (-2.1198, -6.16754e-04, 4.65339e-04, -5.80184e-05, 3.77877e-06, -2.44485e-07, 5.3818e-07, -9.4425e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939613B2/embodiment-5")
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
