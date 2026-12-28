"""US12535661B2/example-3: camera lens, 8 elements, 32.769 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 32.769 / 1.3
HALF_FIELD = 33.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (-34.982, 1.72, (1.56732, 42.8)),  # 1
    (-1471.329, 0.26, None),
    (32.035, 4.31, (2.001, 29.1)),
    (62.05, 4.23, None),
    (INF, -1.32, None),  # 5: stop
    (39.41, 6.35, (1.76802, 49.2)),
    (-62.914, 0.26, None),
    (240.996, 9.76, (1.83481, 42.7)),
    (-24.711, 1.22, (1.95906, 17.5)),
    (70.238, 2.27, None),  # 10
    (-134.854, 1.3, (1.51742, 52.4)),
    (30.947, 10.29, (2.001, 29.1)),
    (-79.769, 8.91, None),
    (-52.288, 3.17, (1.5311, 55.9)),
    (39.677, 2.33, None),  # 15
    (INF, 1.32, (1.51633, 64.1)),
    (INF, 1.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -6.13545e-06, -1.44574e-09, -1.47924e-11, 0.0, 0.0),
    7: (0.0, 8.86317e-06, -8.16501e-09, -3.29535e-12, 0.0, 0.0),
    14: (0.0, -2.05387e-04, 6.74266e-07, -8.45397e-10, -3.06569e-12, 9.44273e-15),
    15: (0.0, -1.54301e-04, 6.03056e-07, -1.54705e-09, 2.25864e-12, -1.37472e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12535661B2/example-3")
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
