"""US9958653B2/example-2: wide-angle lens, 14 elements, 12.22 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 12.22 / 1.28
HALF_FIELD = 46.155

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.044, 1.5, (1.48749, 70.23)),  # 1
    (20.661, 2.17, None),
    (23.93, 1.5, (1.497, 81.61)),
    (16.138, 5.37, None),
    (21.611, 1.5, (1.8061, 40.92)),  # 5
    (11.913, 2.85, None),
    (24.962, 3.44, (2.001, 29.13)),
    (53.374, 0.4, None),
    (34.784, 5.15, (2.001, 29.13)),
    (-53.257, 1.0, (1.54814, 45.79)),  # 10
    (14.97, 11.39, None),
    (-28.403, 1.2, (1.85478, 24.8)),
    (20.951, 6.03, (1.72, 43.69)),
    (-33.655, 0.8, None),
    (INF, 0.4, None),  # 15: stop
    (49.077, 5.33, (1.91082, 35.25)),
    (-31.682, 0.4, None),
    (45.282, 6.08, (1.497, 81.61)),
    (-19.966, 1.2, (2.001, 29.13)),
    (-55.421, 2.4, None),  # 20
    (-342.302, 1.2, (1.7432, 49.34)),
    (41.214, 7.06, None),
    (47.308, 5.7, (1.6935, 53.21)),
    (-19.021, 0.4, None),
    (-62.081, 2.0, (1.8, 29.84)),  # 25
    (-1714.984, 11.27, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.99414e-05, -5.18429e-08, 6.69658e-14),
    6: (-0.577, -4.36841e-05, -1.9553e-07, 3.83789e-11),
    21: (0.0, 6.67877e-05, -1.58982e-07, 4.64529e-10),
    22: (0.0, 7.70376e-05, -5.50923e-08, 5.33851e-10),
    23: (0.0, -1.24954e-05, 8.81283e-08, 9.00353e-12),
    24: (0.0, 4.48788e-05, -4.0073e-08, 3.07057e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-2")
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
